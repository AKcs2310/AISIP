#include <iostream>
#include <fstream>
#include <string>
#include <filesystem>
#include <algorithm>
#include <cctype>

using namespace std;
namespace fs = std::filesystem;

/*
  Reads CPU usage percentage from /proc/stat
*/
double getCPUUsage() {
    static long long lastIdle = 0;
    static long long lastTotal = 0;

    ifstream file("/proc/stat");

    string cpu;
    long long user, nice, system, idle, iowait, irq, softirq, steal;

    file >> cpu >> user >> nice >> system >> idle
         >> iowait >> irq >> softirq >> steal;

    long long idleTime = idle + iowait;
    long long totalTime = user + nice + system + idle
                         + iowait + irq + softirq + steal;

    long long totalDiff = totalTime - lastTotal;
    long long idleDiff = idleTime - lastIdle;

    lastTotal = totalTime;
    lastIdle = idleTime;

    if (totalDiff == 0) return 0.0;

    return (100.0 * (totalDiff - idleDiff)) / totalDiff;
}

/*
  Returns used memory in MB
*/
double getMemoryUsageMB() {
    ifstream file("/proc/meminfo");

    string key;
    double value;
    string unit;

    double memTotal = 0;
    double memAvailable = 0;

    while (file >> key >> value >> unit) {
        if (key == "MemTotal:")
            memTotal = value;
        else if (key == "MemAvailable:")
            memAvailable = value;
    }

    // Convert from KB to MB
    return (memTotal - memAvailable) / 1024.0;
}

/*
  Counts total number of processes
*/
int getProcessCount() {
    int count = 0;

    for (const auto& entry : fs::directory_iterator("/proc")) {
        string pid = entry.path().filename().string();
        if (all_of(pid.begin(), pid.end(), ::isdigit)) {
            count++;
        }
    }

    return count;
}

/*
  Returns a list of top 5 processes (PID, Name, Memory)
*/
string getTopProcesses() {
    string result;
    int shown = 0;

    for (const auto& entry : fs::directory_iterator("/proc")) {
        if (shown >= 5)
            break;

        string pid = entry.path().filename().string();
        if (!all_of(pid.begin(), pid.end(), ::isdigit))
            continue;

        string statusPath = "/proc/" + pid + "/status";
        ifstream file(statusPath);

        if (!file.is_open())
            continue;

        string line, name, memory;

        while (getline(file, line)) {
            if (line.rfind("Name:", 0) == 0)
                name = line.substr(6);
            else if (line.rfind("VmRSS:", 0) == 0)
                memory = line.substr(7);
        }

        result += "PID: " + pid +
                  ", Name:" + name +
                  ", Memory:" + memory + "\\n";

        shown++;
    }

    return result;
}

/*
  Saves everything as JSON for AI + Web + GUI
*/
void saveAsJSON(double cpu,
                double memory,
                int processCount,
                const string& processList) {

    ofstream out("system_data.json");

    out << "{\n";
    out << "  \"cpu_usage\": " << cpu << ",\n";
    out << "  \"memory_usage\": " << memory << ",\n";
    out << "  \"total_processes\": " << processCount << ",\n";
    out << "  \"top_processes\": \"" << processList << "\"\n";
    out << "}\n";

    out.close();
}

/*
  MAIN
*/
int main() {
    cout << "Reading system data...\n";

    double cpuUsage = getCPUUsage();
    double memoryUsage = getMemoryUsageMB();
    int processCount = getProcessCount();
    string topProcesses = getTopProcesses();

    saveAsJSON(cpuUsage,
               memoryUsage,
               processCount,
               topProcesses);

    cout << "System data saved to system_data.json\n";
    return 0;
}
