from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# --- CONFIGURACIÓN ---
URL = "http://10.10.25.68/tcu-html/index.html"
USER = "admin"
PASS = "harris2009"

def get_text_by_id(driver, wait, element_id, label):
    """Busca un elemento, extrae su texto y lo imprime."""
    try:
        element = wait.until(EC.presence_of_element_located((By.ID, element_id)))
        val = element.text.strip()
        print(f"{label:.<25} {val}")
        return val
    except:
        print(f"⚠️ No se encontró: {label} ({element_id})")
        return "N/A"

# Inicializar Driver
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10) # Espera máxima de 10 seg por elemento

try:
    # 1. LOGIN
    driver.get(URL)
    wait.until(EC.presence_of_element_located((By.NAME, "hrs_login_username"))).send_keys(USER)
    driver.find_element(By.ID, "hrs_login_password").send_keys(PASS + Keys.RETURN)

    # 2. SECCIÓN: POTENCIA (Menu 3)
    wait.until(EC.element_to_be_clickable((By.ID, "menuBtn3"))).click()
    print("\n--- MÉTRICAS DE POTENCIA ---")
    potencia_ids = {
        "o_cab_fwdpwr": "Fwd Pwr",
        "o_cab_refld": "Refld Pwr",
        "o_cab_alc": "ALC",
        "o_fwdRefInput": "FPR",
        "o_sys_fwdpwr": "System Fwd Pwr",
        "o_sys_refld": "System Refld Pwr"
    }
    for eid, lbl in potencia_ids.items():
        get_text_by_id(driver, wait, eid, lbl)

    # 3. SECCIÓN: ETAPAS DE POTENCIA (Navegación combinada)
    # Nota: Siguiendo tu lógica de clics para llegar a las etapas
    for btn in ["menuBtn5", "menuBtn2"]:
        wait.until(EC.element_to_be_clickable((By.ID, btn))).click()
    
    print("\n--- ESTADO DE ETAPAS (PA) ---")
    for i in range(1, 7): # De pa_i1 a pa_i6 (S8 a S3 en tu orden)
        get_text_by_id(driver, wait, f"pa_i{i}", f"I(A) S{9-i}")
        get_text_by_id(driver, wait, f"pa_pout{i}", f"Pout(w) S{9-i}")

    # 4. SECCIÓN: PDU / IPA (Menu 5 -> 1 -> 2)
    for btn in ["menuBtn5", "menuBtn1", "menuBtn2"]:
        wait.until(EC.element_to_be_clickable((By.ID, btn))).click()

    print("\n--- PDU & IPA ---")
    pdu_ipa_ids = {
        "dcm_excAPwrMeter": "PwrOExA",
        "dcm_excBPwrMeter": "PwrOExB",
        "dcm_pduAInPwr": "Input PDU A",
        "dcm_pduACurr": "Current PDU A",
        "dcm_ipaAOutPwr": "IPA A OP",
        "dcm_ipaACurr": "IPA A Current"
    }
    for eid, lbl in pdu_ipa_ids.items():
        get_text_by_id(driver, wait, eid, lbl)

    # 5. SECCIÓN: FUENTE DE PODER Y TEMP (Menu 4 / 5)
    wait.until(EC.element_to_be_clickable((By.ID, "menuBtn4"))).click()
    print("\n--- POWER SUPPLY & SENSORES ---")
    sensores_ids = {
        "ps_movA_AVE": "P.S. Average",
        "ps_lvps_p5": "+1.2V",
        "sys_inTemp": "Inlet Temp",
        "sys_outTemp": "Outlet Temp",
        "sys_flow": "Flow"
    }
    for eid, lbl in sensores_ids.items():
        get_text_by_id(driver, wait, eid, lbl)

finally:
    print("\nMonitoreo finalizado.")
    driver.quit()