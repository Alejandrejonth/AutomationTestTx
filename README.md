# TCU Monitoring Scraper (Selenium-based)
## This Python tool automates the extraction of critical telemetry data from a Transmitter Control Unit (TCU) web interface. It efficiently scrapes real-time metrics including power levels, PA status, voltage, and cooling system data.
![1](https://github.com/user-attachments/assets/f36c8276-38b2-4956-be78-15e6c9ed4354)

## 📋 Features
The script navigates through the TCU's internal menus to gather:
![3](https://github.com/user-attachments/assets/ed736b69-8867-4151-86e3-23780a0857b5)

Power Metrics: Forward Power, Reflected Power, ALC, and FPR.

PA Status (S3-S8): Current I(A) and Output Power Pout(W) per stage.

PDU & IPA: Input power and current for Distribution Units and Pre-amplifiers.

Power Supply: Phase readings (AB, BC, CA) and control voltages (+VA, -VA, 1.2V, 2.5V).

Environmental: Inlet/Outlet temperatures and airflow status.
![4](https://github.com/user-attachments/assets/2d14dcf4-208c-46b6-88c5-8ae600ae9d97)

## 🛠️ Tech Stack & Requirements
Language: Python 3.x

Automation: Selenium WebDriver

Driver: ChromeDriver (matching your Chrome version)

## 🚀 Installation & Usage
Clone the repository:

### git clone https://github.com/your-user/tcu-monitoring-scraper.git
Install dependencies:

### pip install selenium
Configure credentials: Open the script and update the USER and PASS constants at the top:

### Python
USER = "your_admin_username"
PASS = "your_secure_password"
![2](https://github.com/user-attachments/assets/2c73200b-b432-41c3-be16-860363c98f4e)


