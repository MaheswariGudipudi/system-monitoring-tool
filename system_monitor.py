"""
Automated System Monitoring Tool
Self-Learning Python Project - OOP & File Handling Practice
Author: Maheswari Gudipudi | MCA Graduate
Created: August 2026
Certification: Python Programming | Kodnest Technologies | 2024
"""

import datetime
import random

class SystemMonitor:
    """Class to simulate system process monitoring using OOP concepts"""
    
    def __init__(self):
        """Constructor: Initialize log file name and default status"""
        self.log_file = "system_logs.txt"
        self.health_status = "Unknown"
        
    def generate_sample_logs(self):
        """Simulates system process logs for monitoring"""
        logs = []
        statuses = ["SUCCESS", "ERROR", "WARNING"]
        for i in range(10):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status = random.choice(statuses)
            logs.append(f"{timestamp} | Work Process {i} | Status: {status}")
        return logs
    
    def write_logs_to_file(self, logs):
        """File Handling: Write logs to file for documentation and team review"""
        with open(self.log_file, "w") as file:
            for log in logs:
                file.write(log + "\n")
        print(f"Logs written to {self.log_file}")
    
    def check_system_health(self):
        """Debugging & Troubleshooting: Analyze logs for errors"""
        error_count = 0
        with open(self.log_file, "r") as file:
            for line in file:
                if "ERROR" in line:
                    error_count += 1
        
        if error_count > 3:
            self.health_status = "CRITICAL"
        elif error_count > 0:
            self.health_status = "WARNING"
        else:
            self.health_status = "HEALTHY"
        
        return self.health_status
    
    def generate_report(self):
        """Clean, maintainable code following software development principles"""
        print("="*50)
        print("SYSTEM HEALTH CHECK REPORT")
        print("="*50)
        print(f"Check Time: {datetime.datetime.now()}")
        print(f"System Status: {self.health_status}")
        print("Documentation: Report generated for team knowledge base")
        print("="*50)

# Main execution - Agile practice: iterative development
if __name__ == "__main__":
    monitor = SystemMonitor()
    
    # Step 1: Generate sample logs
    sample_logs = monitor.generate_sample_logs()
    
    # Step 2: File handling practice
    monitor.write_logs_to_file(sample_logs)
    
    # Step 3: Debugging & troubleshooting
    status = monitor.check_system_health()
    
    # Step 4: Reporting with clean code principles
    monitor.generate_report()
    
    print("Project complete. Managed using Git version control.")