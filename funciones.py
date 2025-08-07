import csv

def abrir_csv(ruta):
#abre el csv de naciones olimpicas y devuelve en tres listas las filas
#una fila continentes, paises y atletas
  try:
      with open(ruta, "r", newline="", encoding="utf-8") as archivo:
          lector = csv.reader(archivo)
          lista1=[]
          lista2=[]
          lista3=[]
          for linea in lector:
            lista1.append(linea[0])
            lista2.append(linea[1])
            lista3.append(linea[2])
          return lista1[1:], lista2[1:], lista3[1:]
  except FileNotFoundError:
      print(f"Error: El archivo {ruta} no fue encontrado.")
      return [],[],[]

def strip(lista,caracteres=" \t\n"):
    #dada una lista de la extraccion del txt (en este caso).
    #elimina los saltos de linea, las tabulaciones y espacios.
    lista_limpia=[]
    for cadena in lista:
        inicio=0
        fin=len(cadena)-1
        while inicio<=fin and cadena[inicio] in caracteres:
            inicio+=1
        while inicio<=fin and cadena[fin] in caracteres:  
            fin-=1  
        lista_limpia.append(cadena[inicio:fin+1])
    return lista_limpia

def abrir_txt(ruta):
    #abre el archivo txt y cuando ve el ":" agrega lo demas
    #devuelve el contenido del txt en una lista ya strippeada
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido_txt = []
            for linea in archivo:
                for elemento in range(len(linea)):
                    if linea[elemento]==":":
                        contenido_txt.append(linea[elemento+1:])
            return strip(contenido_txt, caracteres=" \t\n")
    except FileNotFoundError:
        print(f"Error: El archivo {ruta} no fue encontrado.")

def filtrar_paises(lista):
    #dada una lista, nos devuelve una lista sin repeticion. en este caso seria para poner la lista de paises
    filtrada = []
    for elemento in (lista):
        if elemento not in filtrada:
            filtrada.append(elemento)
    return filtrada


def split(contenido, separador):
    #cada vez que aparece el separador appendea lo de antes como elemento
    lista=[]
    palabra=""
    for i in contenido:
        if i!=separador:
            palabra+=i
        else:
            lista.append(palabra)
            palabra=""
    if palabra!="":
        lista.append(palabra)
    return lista

def lower_case(cadena):
    #convierte una cadena en minuscula
    resultado = ""
    for letra in cadena:
        if "A" <= letra <= "Z":
            letra = chr(ord(letra) + 32)
        resultado += letra
    return resultado

def title_case(s):
    #usando la funcion lower_case, convierte la primera a mayusucla
    s = lower_case(s)
    if len(s)> 0:
        s = chr(ord(s[0]) - 32) + s[1:]
    return s

def filtrar_continente(lista1, lista2):
    #dada una lista de continentes (lista1) y una segunda lista de paises (lista2),
    # devuvelve una lista con los paises pertenecientes al continente ingresado.
  ingreso=strip(input("Ingrese un continente:  ")," ")
  ingreso=title_case(ingreso)
  if ingreso not in lista1:
    print("El ingreso del continente no es valido.")
    return[]
  lista_nueva=[]
  for elemento in range(len(lista1)):
    if lista1[elemento]==ingreso and (lista2[elemento] not in lista_nueva):
      lista_nueva.append(lista2[elemento])
  return lista_nueva

def calcular_medallas(lista_txt, pos, movimiento, persona_foj):
    #calcula cuantas medallas de oro, plata, bronce para un pais o para un atleta.
    # devuelve en formato int cuantas medallas
    #damos como parametro, la lista limpia de txt, pos seria el pais o el atleta,
    # moviomiento seria la cantidad de saltos, persona_foj seria la lista de atletas o paises
    oro = 0
    plata = 0
    bronce = 0
    for i in range(pos, len(lista_txt), 3):
        if persona_foj == lista_txt[i]:
            # verificar si encontramos al atleta o pais correcto
            medallas_act = split(lista_txt[i + movimiento], ",")
            # validamos si hay tres valores en la lista de medallas
            if len(medallas_act) == 3:
                try:
                    oro += int(medallas_act[0])
                    plata += int(medallas_act[1])
                    bronce += int(medallas_act[2])
                except ValueError:
                    print(f"Error: No se pudo convertir a entero una de las medallas para el atleta {persona_foj}.")
            else:
                print(f"Advertencia: Datos de medallas incompletos para el atleta {persona_foj}. Datos: {medallas_act}")
    return oro, plata, bronce

def calcular_medallas_totales(persona_foj, lista_txt):
    #le damos como parametro un atleta o pais y la lista limpia del txt
    # y nos devuelve la suma total de las medallas usando la funcion calcular_medallas()
    oro, plata, bronce = calcular_medallas(lista_txt,1,1,persona_foj)
    return oro+plata+bronce

def pedir_entero():
  seguir=False
  while not seguir:
    try:
      n=int((input("Ingrese un numero : ")))
    except:
      print("No es valido, debe ingresar un numero")
    else:
      if n>=0:
        seguir=True
  
  return n
  
  
def ingrese_numero(deportistas, lista_paises, lista_txt):
    #dada una lista de atletas, una lista de paises filtrada y la lista del txt,
    # pedimos al usuario un numero para que escriba en un archivo txt que atletas
    # y su pais correspondiente ganaron esa cantidad de medallas.
    
    cantidad_medallas=pedir_entero()
    atletas_con_medallas = []
    for i in range(len(deportistas)):
        participante = deportistas[i]
        pais = lista_paises[i]
        oro, plata, bronce = calcular_medallas(lista_txt,0,2,participante)
        total_medallas = oro+plata+bronce
        if total_medallas == cantidad_medallas:
            atletas_con_medallas.append([participante, pais, total_medallas])
    if atletas_con_medallas:
      with open("atletas_medallas.txt", "w", encoding="utf-8") as archivo:
          for participante, pais, total_medallas in atletas_con_medallas:  
            archivo.write(participante+" ("+pais+")" + "\n")
          print("El archivo se creo correctamente")
    else:
        print("No se encontraron atletas con esa cantidad de medallas.")
        
def mostrar_medallas_pais(lista_paises, lista_txt):
    #en lista_paises iria lista filtrada
    #dada una lista de paises y la lista_txt devuelve la suma de las medallas del pais
    medallas_totales=[]
    for i in lista_paises:
        medallas_totales.append(calcular_medallas_totales(i, lista_txt))
    return lista_paises, medallas_totales

def paises_medallas(lista1, lista2):
    paises, medallero = lista1, lista2
  
    for i in range(len(paises)):
        print(f"{paises[i]}: {medallero[i]} medallas")

def ordenar_mayor(paises, lista1, lista2, lista3):
    for a in range(len(paises) - 1):
        for r in range(a + 1, len(paises)):
            if (lista1[r] > lista1[a]) or (lista1[r] == lista1[a] and lista2[r] > lista2[a]) or (lista1[r] == lista1[a] and lista2[r] == lista2[a] and lista3[r] > lista3[a]):
                # intercambia posiciones de los elementos en todas las listas segun la cantidad de cada medalla
                lista1[r], lista1[a] = lista1[a], lista1[r]
                lista2[r], lista2[a] = lista2[a], lista2[r]
                lista3[r], lista3[a] = lista3[a], lista3[r]
                paises[r], paises[a] = paises[a], paises[r]
   
def triple_ordenamiento(paises, lista_txt):
    medallas_bronce = []
    medallas_plata = []
    medallas_oro = []
    for pais in paises:
        oro, plata, bronce = calcular_medallas(lista_txt, 1, 1, pais)
        medallas_bronce.append(bronce)
        medallas_plata.append(plata)
        medallas_oro.append(oro)

    ordenar_mayor(paises, medallas_oro, medallas_plata, medallas_bronce)

    print("\n Ranking olimpico: \n")
    for i in range(len(paises)):
        print(paises[i]+":", "Oro:", medallas_oro[i], ", Plata:", medallas_plata[i], ", Bronce:", medallas_bronce[i])

# llamamos a triple_ordenamiento desde ranking_olimpico
def ranking_olimpico(paises_repetidos, contenido_archivo_txt):
    #le pasas la lista de paises con repeticion y el contenido de txt
    paises = filtrar_paises(paises_repetidos)
    triple_ordenamiento(paises, contenido_archivo_txt)