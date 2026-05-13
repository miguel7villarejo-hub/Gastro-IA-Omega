import json
import os
import random
import time
import webbrowser
import urllib.parse
import pyttsx3

# --- COLORES ---
VERDE = '\033[92m'
AMARILLO = '\033[93m'
ROJO = '\033[91m'
AZUL = '\033[94m'
CIAN = '\033[96m'
MAGENTA = '\033[95m'
RESET = '\033[0m'
NEGRILLA = '\033[1m'

# --- GESTIÓN DE ARCHIVOS ---
ARCHIVO_PERFIL = "perfil.json"

def cargar_perfil():
    if os.path.exists(ARCHIVO_PERFIL):
        with open(ARCHIVO_PERFIL, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"nombre": "Chef Pro", "alergias": ["langosta", "marisco"], "ciudad": "Madrid", "puntos": 1250}

def guardar_perfil(p):
    with open(ARCHIVO_PERFIL, "w", encoding="utf-8") as f:
        json.dump(p, f, indent=4)

perfil = cargar_perfil()

# --- MOTOR DE VOZ ROBUSTO ---
def decir(texto):
    print(f"{AZUL}📢 IA:{RESET} {texto}")
    try:
        motor = pyttsx3.init()
        voces = motor.getProperty('voices')
        for v in voces:
            if "spanish" in v.name.lower():
                motor.setProperty('voice', v.id)
        motor.setProperty('rate', 190)
        motor.say(texto)
        motor.runAndWait()
        motor.stop()
    except:
        pass

def limpiar():
    os.system('cls' if os.name == 'nt' else 'clear')

# --- FUNCIONES ESPECIALES ---
def ruleta_rusa_gastronomica():
    opciones = ["Sushi", "Pizza Gourmet", "Burguer Smash", "Tacos", "Ramen", "Pasta", "Tapas", "Paella", "Chino", "Kebab"]
    decir("Iniciando la ruleta rusa gastronómica. Cruza los dedos.")
    for i in range(15):
        temp = random.choice(opciones)
        print(f"\t>> {CIAN}{temp}{RESET}          ", end="\r")
        time.sleep(0.1 + (i * 0.01))
    resultado = random.choice(opciones)
    print(f"\n\n{VERDE}✨ DESTINO: {resultado.upper()} ✨{RESET}")
    decir(f"Ha salido {resultado}. Una elección arriesgada pero deliciosa.")
    return resultado

def mostrar_estrategia():
    print(f"\n{MAGENTA}📈 ESTRATEGIA DE CRECIMIENTO V.I.P.{RESET}")
    estrategias = [
        "1. SEO Local: Responde reseñas en menos de 24h.",
        "2. Plato Instagrammable: Crea algo visualmente único.",
        "3. Micro-influencers: Colabora con perfiles de nicho en tu ciudad.",
        "4. Ingeniería de Menú: Resalta los platos con más margen de beneficio."
    ]
    for e in estrategias:
        print(e)
    decir("Aquí tienes las claves para dominar el mercado hostelero.")
    input("\nPresiona Enter para volver...")

# --- MENÚ PRINCIPAL ---
def menu():
    limpiar()
    print(f"{AZUL}{'='*55}{RESET}")
    print(f"{AMARILLO}{NEGRILLA}    GASTRO-IA OMEGA V100.0 | SISTEMA TOTAL INTEGRADO {RESET}")
    print(f"{AZUL}{'='*55}{RESET}")
    print(f"1. {CIAN}👤 MI PERFIL{RESET} (Alergias y Puntos)")
    print(f"2. {VERDE}🌐 EXPLORADOR IA{RESET} (Rastreo Maps/TikTok/Insta)")
    print(f"3. {ROJO}🎲 RULETA RUSA{RESET} (El azar decide tu cena)")
    print(f"4. {MAGENTA}🌍 CULTURA LOCAL{RESET} (Platos, Propinas y Sitios)")
    print(f"5. {AMARILLO}💳 PAGO QR & CUENTAS{RESET} (Suma de Puntos)")
    print(f"6. {AZUL}📈 ESTRATEGIA PRO{RESET} (Tips de Negocio)")
    print(f"7. {RESET}🚪 SALIR{RESET}")
    print(f"{AZUL}{'-'*55}{RESET}")
    
    opc = input(f"\n{NEGRILLA}¿Qué acción deseas ejecutar?: {RESET}")

    if opc == "1":
        decir(f"Hola {perfil['nombre']}. Tus alergias actuales son {perfil['alergias']}. Tienes {perfil['puntos']} puntos.")
        print(f"\n{CIAN}--- INFO DE USUARIO ---{RESET}")
        print(f"Ciudad: {perfil['ciudad']}\nAlergias: {perfil['alergias']}\nPuntos: {perfil['puntos']}")
        input("\nPulse Enter para volver...")
        menu()

    elif opc == "2":
        antojo = input("\n¿Qué buscas hoy?: ")
        decir(f"Buscando {antojo} en {perfil['ciudad']}. Aplicando filtros de seguridad.")
        exclusiones = " -".join(perfil['alergias'])
        query = urllib.parse.quote(f"{antojo} en {perfil['ciudad']} -{exclusiones}")
        webbrowser.open(f"https://www.google.com/maps/search/{query}")
        webbrowser.open(f"https://www.tiktok.com/search/video?q={urllib.parse.quote(antojo + ' ' + perfil['ciudad'])}")
        webbrowser.open(f"https://www.instagram.com/explore/tags/{antojo.replace(' ', '')}{perfil['ciudad']}/")
        menu()

    elif opc == "3":
        res = ruleta_rusa_gastronomica()
        if input("\n¿Quieres buscar restaurantes de este tipo? (s/n): ").lower() == 's':
            webbrowser.open(f"https://www.google.com/maps/search/{res}+{perfil['ciudad']}")
        menu()

    elif opc == "4":
        lugar = input("\n¿A qué ciudad/país viajas?: ")
        decir(f"Analizando cultura local de {lugar}. Buscando platos y sistema de propinas.")
        webbrowser.open(f"https://www.google.com/search?q=platos+tipicos+que+comer+en+{lugar}")
        webbrowser.open(f"https://www.google.com/search?q=cuanto+se+deja+de+propina+en+{lugar}")
        webbrowser.open(f"https://www.google.com/maps/search/sitios+historicos+gastronomia+{lugar}")
        menu()

    elif opc == "5":
        total = float(input("\nImporte de la factura (€): "))
        personas = int(input("¿Entre cuántos dividís?: "))
        decir(f"Calculando. Son {total/personas:.2f} euros por persona. Generando código Q R.")
        perfil['puntos'] += int(total)
        guardar_perfil(perfil)
        print(f"{VERDE}✅ Pago OK. Has ganado {int(total)} puntos. Total: {perfil['puntos']}{RESET}")
        input("\nPresiona Enter...")
        menu()

    elif opc == "6":
        mostrar_estrategia()
        menu()

    elif opc == "7":
        decir("Cerrando Gastro I A. ¡Hasta la próxima, Chef!")
    
    else:
        decir("Esa opción no existe en mi base de datos.")
        menu()

if __name__ == "__main__":
    decir("Iniciando sistema central. Todas las funciones están operativas.")
    menu()