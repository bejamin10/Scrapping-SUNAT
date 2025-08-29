# %%
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait  #Para espera de carga de páginas
from selenium.webdriver.support import expected_conditions as EC #Espera que carge los elementos bajo una condicion
from selenium.webdriver.common.by import By #a traves de ciertos elementos html
import time
import pandas as pd

# %%
#AÑADIR RUTA 
df = pd.read_excel(path)

# %%
#Opciones de navegacion
options = webdriver.ChromeOptions()
options.add_argument('--start-maximized')
options.add_argument('--disable-extensions')

driver_path = r'C:\Users\BBARTOLOMEE\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe'

driver = webdriver.Chrome(options = options)

#Iniciar navegador
driver.get('https://e-consultaruc.sunat.gob.pe/cl-ti-itmrconsruc/FrameCriterioBusquedaWeb.jsp')

#WebDriverWait(driver, 5)\
#    .until(EC.element_to_be_clickable((By.CSS_SELECTOR,'input.form-control'.replace(' ','.'))))\
#    .click()

#Lista para almacenar
URL_rechazados = []    
resultados = []
i = 0

for ruc in df['RUCCOMPANIA']:
    time.sleep(2)
    try:

        WebDriverWait(driver, 15)\
            .until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'input#txtRuc'))).clear()
    
        WebDriverWait(driver, 15)\
            .until(EC.element_to_be_clickable((By.CSS_SELECTOR,'input#txtRuc')))\
            .send_keys(ruc)

        WebDriverWait(driver, 15)\
            .until(EC.element_to_be_clickable((By.CSS_SELECTOR,'button.btn btn-primary'.replace(' ','.'))))\
            .click()
        
        #try:
        WebDriverWait(driver, 15)\
            .until(EC.element_to_be_clickable((By.CSS_SELECTOR,'button.btn btn-primary btn-sm btnInfRepLeg'.replace(' ','.'))))\
            .click()
        #except:
        #URL_rechazados.append(ruc)
        #driver.back()
        
        time.sleep(2)
        #go_back = driver.find_element(By.XPATH, '//a[text()="[Go Back]"]')
        page_source = driver.page_source

        if "The requested URL was rejected" in page_source:
            print(f'URL Rejected detectado para RUC: {ruc}, regresando a la página anterior.')
            URL_rechazados.append(ruc)    
        
        else:
            WebDriverWait(driver, 15)\
                .until(EC.element_to_be_clickable((By.XPATH,'/html/body/div/div[2]')))

            WebDriverWait(driver, 15)\
                .until(EC.element_to_be_clickable((By.XPATH,'/html/body/div/div[2]/div[2]/div[2]/div')))

            filas = driver.find_elements(By.XPATH, '/html/body/div/div[2]/div[2]/div[2]/div/div/table/tbody/tr')

            for fila in filas:
                columnas = fila.find_elements(By.TAG_NAME, 'td')
                if len(columnas) >= 5:
                    Documento = columnas[0].text
                    Numero_doc = columnas[1].text
                    Nombre = columnas[2].text
                    Cargo = columnas[3].text
                    Fecha_desde = columnas[4].text
                    resultados.append({'RUC': ruc, 'Documento': Documento, 'Numero_doc': Numero_doc, 'Nombre': Nombre, 'Cargo': Cargo, 'Fecha': Fecha_desde})

            """Documento = driver.find_element(By.XPATH,'/html/body/div/div[2]/div[2]/div[2]/div/div/table/tbody/tr/td[1]').text
            Numero_doc = driver.find_element(By.XPATH,'/html/body/div/div[2]/div[2]/div[2]/div/div/table/tbody/tr/td[2]').text
            Nombre = driver.find_element(By.XPATH,'/html/body/div/div[2]/div[2]/div[2]/div/div/table/tbody/tr/td[3]').text
            Cargo = driver.find_element(By.XPATH,'/html/body/div/div[2]/div[2]/div[2]/div/div/table/tbody/tr/td[4]').text
            Fecha_desde = driver.find_element(By.XPATH,'/html/body/div/div[2]/div[2]/div[2]/div/div/table/tbody/tr/td[5]').text"""

            #texto_columnas = texto_columnas.split('DNI')[1]

        
            #driver.refresh()
            driver.back()
            driver.back()
            i = i +1
    except Exception as e:
        print(f'Error al procesar el RUC: {ruc}, error: {e}')  
        driver.back()
        driver.back()
        #continue

df_resultados = pd.DataFrame(resultados)

print(df_resultados)

driver.quit()

# %%
print(df_resultados)

# %%
len(URL_rechazados)

# %%
print(type(df_resultados))

# %%

for url in URL_rechazados:
    print(url)
len(URL_rechazados)

# %%
df_resultados.to_excel('Resultado_2.xlsx',index=0)

# %%
df_rechazados=pd.DataFrame(URL_rechazados)

# %%
df_rechazados.to_excel('Rechazados_2.xlsx',index=0)

# %% [markdown]
# TESIS PRELIMINAR


