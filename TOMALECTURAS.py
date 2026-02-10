from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome() 

# URL del login
login_url = "http://10.10.25.68/tcu-html/index.html" 
driver.get(login_url)

# Espera 
time.sleep(5)

# Completa usuario y contraseña
driver.find_element(By.NAME, "hrs_login_username").send_keys("admin")
driver.find_element(By.ID, "hrs_login_password").send_keys("********")
time.sleep(5)
# Envía el formulario 
driver.find_element(By.ID, "hrs_login_password").send_keys(Keys.RETURN)

# Espera a que se procese el login
time.sleep(5)
boton = driver.find_element(By.ID,"menuBtn3" )
boton.click()

time.sleep(3)  # Espera que cargue

# Busca el div con el dato de Fwd Pwr
try:
    FwdP = driver.find_element(By.ID, "o_cab_fwdpwr")
    dato1 = FwdP.text.strip()
    print(" Fwd Pwr:", dato1)
except:
    print("No se encontró el elemento con ID 'o_cab_fwdpwr'")

# Busca el div con el dato de Refld Pwr
try:
    RefldP = driver.find_element(By.ID, "o_cab_refld")
    dato2 = RefldP.text.strip()
    print(" Refld Pwr:", dato2)
except:
    print("No se encontró el elemento con ID 'o_cab_refld'")

# Busca el div con el dato de ALC
try:
    ALC = driver.find_element(By.ID, "o_cab_alc")
    dato3 = ALC.text.strip()
    print(" ALC:", dato3)
except:
    print("No se encontró el elemento con ID 'o_cab_ALC'")

# Busca el div con el dato de Cab Fwd Pwr R
try:
    FPR = driver.find_element(By.ID, "o_fwdRefInput")
    dato4 = FPR.text.strip()
    print(" FPR:", dato4)
except:
    print("No se encontró el elemento con ID 'o_fwdRefInput")

# Busca el div con el dato de Fwd Pwr2 
try:
    FwdP2 = driver.find_element(By.ID, "o_sys_fwdpwr")
    dato5 = FwdP2.text.strip()
    print(" Fwd Pwr:", dato5)
except:
    print("No se encontró el elemento con ID 'o_sys_fwdpwr'")

# Busca el div con el dato de Refld Pwr2
try:
    RefldP2 = driver.find_element(By.ID, "o_sys_refld")
    dato6 = RefldP2.text.strip()
    print(" Refld Pwr:", dato6)
except:
    print("No se encontró el elemento con ID 'o_sys_refld'")

boton = driver.find_element(By.ID,"menuBtn5" )
boton.click()
time.sleep(3)  # Espera que cargue
boton = driver.find_element(By.ID,"menuBtn2" )
boton.click()
time.sleep(3)  # Espera que cargue

try:
    IS8 = driver.find_element(By.ID, "pa_i1")
    dato7 = IS8.text.strip()
    print(" I(A) S8:", dato7)
    POS8 = driver.find_element(By.ID, "pa_pout1")
    dato8 = POS8.text.strip()
    print(" Pout(w) S8:", dato8)

    IS7 = driver.find_element(By.ID, "pa_i2")
    dato9 = IS7.text.strip()
    print(" I(A) S7:", dato9)
    POS7 = driver.find_element(By.ID, "pa_pout2")
    dato10 = POS7.text.strip()
    print(" Pout(w) S7:", dato10)

    IS6 = driver.find_element(By.ID, "pa_i3")
    dato11 = IS6.text.strip()
    print(" I(A) S6:", dato11)
    POS6 = driver.find_element(By.ID, "pa_pout3")
    dato12 = POS6.text.strip()
    print(" Pout(w) S6:", dato12)

    IS5 = driver.find_element(By.ID, "pa_i4")
    dato13 = IS5.text.strip()
    print(" I(A) S5:", dato13)
    POS5 = driver.find_element(By.ID, "pa_pout4")
    dato14 = POS5.text.strip()
    print(" Pout(w) S5:", dato14)

    IS4 = driver.find_element(By.ID, "pa_i5")
    dato15 = IS4.text.strip()
    print(" I(A) S4:", dato15)
    POS4 = driver.find_element(By.ID, "pa_pout5")
    dato16 = POS4.text.strip()
    print(" Pout(w) S4:", dato16)

    IS3 = driver.find_element(By.ID, "pa_i6")
    dato17 = IS3.text.strip()
    print(" I(A) S3:", dato17)
    POS3 = driver.find_element(By.ID, "pa_pout6")
    dato18 = POS3.text.strip()
    print(" Pout(w) S3:", dato18)

except:
    print("No se encontró el elemento con ID 'o_sys_refld'")

boton = driver.find_element(By.ID,"menuBtn5" )
boton.click()
time.sleep(3)  # Espera que cargue
boton = driver.find_element(By.ID,"menuBtn1" )
boton.click()
time.sleep(3)  # Espera que cargue
boton = driver.find_element(By.ID,"menuBtn2" )
boton.click()
time.sleep(3)  # Espera que cargue

# Busca el div con el dato de Fwd Pwr
try:
    PwOA = driver.find_element(By.ID, "dcm_excAPwrMeter")
    dato19 = PwOA.text.strip()
    print(" PwrOExA:", dato19)
except:
    print("No se encontró el elemento con ID dcm_excAPwrMeter")

try:
    PwOB = driver.find_element(By.ID, "dcm_excBPwrMeter")
    dato20 = PwOB.text.strip()
    print(" PwrOExB:", dato20)
except:
    print("No se encontró el elemento con ID dcm_excBPwrMeter")   

try:
    InPDUA = driver.find_element(By.ID, "dcm_pduAInPwr")
    dato21 = InPDUA.text.strip()
    print(" Input pwr PDU A:", dato21)
except:
    print("No se encontró el elemento con ID dcm_pduAInPwr")  

try:
    InPDUB = driver.find_element(By.ID, "dcm_pduBInPwr")
    dato22 = InPDUB.text.strip()
    print(" Input pwr PDU B:", dato22)
except:
    print("No se encontró el elemento con ID dcm_pduBInPwr")  

try:
    PDUACurr = driver.find_element(By.ID, "dcm_pduACurr")
    dato23 = PDUACurr.text.strip()
    print(" Current PDU A:", dato23)
except:
    print("No se encontró el elemento con ID dcm_pduACurr")  

try:
    PDUBCurr = driver.find_element(By.ID, "dcm_pduBCurr")
    dato24 = PDUBCurr.text.strip()
    print(" Current PDU B:", dato24)
except:
    print("No se encontró el elemento con ID dcm_pduBCurr")  

try:
    ipaAOP = driver.find_element(By.ID, "dcm_ipaAOutPwr")
    dato25 = ipaAOP.text.strip()
    print(" IPA A OP:", dato25)
except:
    print("No se encontró el elemento con ID dcm_ipaAOutPwr") 

try:
    ipaBOP = driver.find_element(By.ID, "dcm_ipaBOutPwr")
    dato26 = ipaBOP.text.strip()
    print(" IPA A OP:", dato26)
except:
    print("No se encontró el elemento con ID dcm_ipaBOutPwr") 

try:
    ipaACurr = driver.find_element(By.ID, "dcm_ipaACurr")
    dato27 = ipaACurr.text.strip()
    print(" IPA B Current:", dato27)
except:
    print("No se encontró el elemento con ID dcm_ipaACurr") 

try:
    ipaBCurr = driver.find_element(By.ID, "dcm_ipaBCurr")
    dato28 = ipaBCurr.text.strip()
    print(" IPA b Current:", dato28)
except:
    print("No se encontró el elemento con ID dcm_ipaBCurr") 


boton = driver.find_element(By.ID,"menuBtn5" )
boton.click()
time.sleep(3)  # Espera que cargue
boton = driver.find_element(By.ID,"menuBtn5" )
boton.click()
time.sleep(3)  # Espera que cargue
boton = driver.find_element(By.ID,"menuBtn4" )
boton.click()
time.sleep(3)  # Espera que cargue


try:
    PSAB = driver.find_element(By.ID, "ps_movA_AB")
    dato29 = PSAB.text.strip()
    print(" Power Supply A-B:", dato29)
except:
    print("No se encontró el elemento con ID ps_movA_AB") 

try:
    PSBC = driver.find_element(By.ID, "ps_movA_BC")
    dato30 = PSBC.text.strip()
    print(" Power Supply B-C:", dato30)
except:
    print("No se encontró el elemento con ID ps_movA_BC") 

try:
    PSCA = driver.find_element(By.ID, "ps_movA_CA")
    dato31 = PSCA.text.strip()
    print(" Power Supply C-A:", dato31)
except:
    print("No se encontró el elemento con ID ps_movA_CA") 

try:
    PSAVE = driver.find_element(By.ID, "ps_movA_AVE")
    dato32 = PSAVE.text.strip()
    print(" Power Supply AVE:", dato32)
except:
    print("No se encontró el elemento con ID ps_movA_AVE") 

try:
    PSPVA = driver.find_element(By.ID, "ps_lvps_pva")
    dato33 = PSPVA.text.strip()
    print(" +VA:", dato33)
except:
    print("No se encontró el elemento con ID ps_lvps_pva") 

try:
    PSNVA = driver.find_element(By.ID, "ps_lvps_mva")
    dato34 = PSNVA.text.strip()
    print(" -VA:", dato34)
except:
    print("No se encontró el elemento con ID ps_lvps_mva") 

try:
    LVPS1 = driver.find_element(By.ID, "ps_lvps_p5")
    dato35 = LVPS1.text.strip()
    print(" +1.2V:", dato35)
except:
    print("No se encontró el elemento con ID ps_lvps_p5") 

try:
    LVPS2 = driver.find_element(By.ID, "ps_lvps_p3")
    dato36 = LVPS2.text.strip()
    print(" +2.5V:", dato36)
except:
    print("No se encontró el elemento con ID ps_lvps_p3") 

boton = driver.find_element(By.ID,"menuBtn5" )
boton.click()
time.sleep(5)  # Espera que cargue
boton = driver.find_element(By.ID,"menuBtn5" )
boton.click()
time.sleep(5)  # Espera que cargue

try:
    inTemp = driver.find_element(By.ID, "sys_inTemp")
    dato37 = inTemp.text.strip()
    print(" Inlet Temp:", dato37)
except:
    print("No se encontró el elemento con ID sys_inTemp") 
try:
    OuTemp = driver.find_element(By.ID, "sys_outTemp")
    dato38 = OuTemp.text.strip()
    print(" Outlet Temp:", dato38)
except:
    print("No se encontró el elemento con ID sys_outTemp") 

try:
    AirTemp = driver.find_element(By.ID, "sys_airTemp")
    dato39 = AirTemp.text.strip()
    print(" Air Temp:", dato39)
except:
    print("No se encontró el elemento con ID sys_airTemp") 

try:
    FlowT = driver.find_element(By.ID, "sys_flow")
    dato40 = FlowT.text.strip()
    print(" Flow:", dato40)
except:
    print("No se encontró el elemento con ID sys_flow") 


# Cierra el navegador
driver.quit()