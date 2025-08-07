from funciones import abrir_csv, abrir_txt, filtrar_continente, mostrar_medallas_pais, paises_medallas, ingrese_numero, ranking_olimpico


def main():
    continentes, paises, atletas = abrir_csv("naciones_olimpicas.csv")
    contenido_archivo_txt= abrir_txt("ganadores(1).txt")
    
    if contenido_archivo_txt and continentes and paises and atletas:
      listado_de_paises_del_continente = filtrar_continente(continentes, paises)
      lista_de_paises_del_cont, medallas_por_pais_del_continente_seleccionado  = mostrar_medallas_pais(listado_de_paises_del_continente,contenido_archivo_txt) 
      paises_medallas(lista_de_paises_del_cont, medallas_por_pais_del_continente_seleccionado)
      ranking_olimpico(paises, contenido_archivo_txt)
      ingrese_numero(atletas, paises,contenido_archivo_txt)


main()