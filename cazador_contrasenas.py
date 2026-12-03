#-------------------------------------------------------------------------------
# UNAD - Universidad Nacional Abierta y a Distancia
# Escuela de Ciencias Básicas, Tecnologia e Ingenieria (ECBTI)
# Curso: Programación (Código: 213023)
# Fase 5 - Entrega Proyecto de Software: Juego Cazador de Contraseñas
# Estudiante: Alberto Eduardo Avila Hernandez | Grupo: 213023_503
# Tutor: Jorge Eduardo Ospina
# Fecha: Diciembre de 2026
#-------------------------------------------------------------------------------

import random
import string
import abc

# 1. JERARQUÍA DE EXCEPCIONES PERSONALIZADAS
class ErrorCazadorContrasenas(Exception):
    """Clase base para todas las excepciones del juego Cazador de Contraseñas."""
    pass

class LongitudInvalidaError(ErrorCazadorContrasenas):
    """Excepción lanzada cuando la longitud solicitada es menor a 8 caracteres."""
    pass

class DatoNoNumericoError(ErrorCazadorContrasenas):
    """Excepción lanzada cuando la entrada del usuario no es un número entero."""
    pass

class ContrasenaIncorrectaError(ErrorCazadorContrasenas):
    """Excepción lanzada cuando la contraseña no cumple las reglas obligatorias de seguridad."""
    pass

# 2. CLASE CONTRASENA (GENERACIÓN Y VALIDACIÓN ESTRICTA)
class Contrasena:
    CARACTERES_ESPECIALES = "¿¡?=)(/¨*+-%&$#!."
    
    def __init__(self, longitud: int):
        self._longitud = longitud
        self._valor = ""
        self._es_valida = False
        
    @property
    def longitud(self) -> int:
        return self._longitud
        
    @property
    def valor(self) -> str:
        return self._valor
        
    @property
    def es_valida(self) -> bool:
        return self._es_valida

    def validar_estructura(self, cadena: str) -> tuple[bool, str]:
        if len(cadena) < 8:
            return False, "La longitud debe ser de al menos 8 caracteres."
            
        if len(set(cadena)) != len(cadena):
            return False, "La contraseña contiene caracteres repetidos."
            
        tiene_mayus = any(c in string.ascii_uppercase for c in cadena)
        tiene_minus = any(c in string.ascii_lowercase for c in cadena)
        tiene_num = any(c in string.digits for c in cadena)
        tiene_especial = any(c in self.CARACTERES_ESPECIALES for c in cadena)
        
        if not tiene_mayus:
            return False, "Falta al menos una letra mayúscula."
        if not tiene_minus:
            return False, "Falta al menos una letra minúscula."
        if not tiene_num:
            return False, "Falta al menos un número (0-9)."
        if not tiene_especial:
            return False, "Falta al menos un carácter especial reglamentario."
            
        return True, "Contraseña 100% válida y segura."

    def generar_aleatoria(self) -> str:
        if self._longitud < 8:
            raise LongitudInvalidaError(f"Longitud inválida: {self._longitud}. El mínimo permitido es 8.")
            
        pool_mayus = string.ascii_uppercase
        pool_minus = string.ascii_lowercase
        pool_num = string.digits
        pool_esp = self.CARACTERES_ESPECIALES
        
        c_mayus = random.choice(pool_mayus)
        c_minus = random.choice(pool_minus)
        c_num = random.choice(pool_num)
        c_esp = random.choice(pool_esp)
        
        usados = {c_mayus, c_minus, c_num, c_esp}
        pool_completo = [c for c in (pool_mayus + pool_minus + pool_num + pool_esp) if c not in usados]
        
        faltantes = self._longitud - 4
        if faltantes > len(pool_completo):
            raise LongitudInvalidaError("La longitud excede el número de caracteres únicos disponibles.")
            
        resto = random.sample(pool_completo, faltantes)
        password_chars = [c_mayus, c_minus, c_num, c_esp] + resto
        random.shuffle(password_chars)
        
        self._valor = "".join(password_chars)
        valida, msg = self.validar_estructura(self._valor)
        self._es_valida = valida
        
        if not self._es_valida:
            raise ContrasenaIncorrectaError(f"Fallo de generación interna: {msg}")
            
        return self._valor

# 3. JERARQUÍA POLIMÓRFICA DE COFRES
class Cofre(abc.ABC):
    def __init__(self, nombre: str, puntos: int):
        self._nombre = nombre
        self._puntos = puntos
        
    @property
    def nombre(self) -> str:
        return self._nombre
        
    @property
    def puntos(self) -> int:
        return self._puntos
        
    @abc.abstractmethod
    def abrir_cofre(self) -> str:
        pass

class CofreComun(Cofre):
    def __init__(self):
        super().__init__("Cofre Común", 10)
    def abrir_cofre(self) -> str:
        return f"¡Has abierto un {self.nombre}! Ganaste +{self.puntos} puntos."

class CofreRaro(Cofre):
    def __init__(self):
        super().__init__("Cofre Raro", 25)
    def abrir_cofre(self) -> str:
        return f"¡Increíble! ¡Abriste un {self.nombre}! Ganaste +{self.puntos} puntos."

class CofreLegendario(Cofre):
    def __init__(self):
        super().__init__("Cofre Legendario", 50)
    def abrir_cofre(self) -> str:
        return f"¡BOTÍN LEGENDARIO! Abriste un {self.nombre} y obtienes +{self.puntos} PUNTOS EXTRAS."

class CofreMaldito(Cofre):
    def __init__(self):
        super().__init__("Cofre Maldito", -20)
    def abrir_cofre(self) -> str:
        return f"¡CUIDADO! La contraseña era inválida y desató la trampa del {self.nombre}. Pierdes {abs(self.puntos)} puntos."

# 4. CLASE GESTORA PRINCIPAL
class JuegoCazador:
    def __init__(self):
        self._puntaje_total = 0
        self._ronda = 0
        self._cofres_positivos = [CofreComun, CofreRaro, CofreLegendario]
        
    @property
    def puntaje_total(self) -> int:
        return self._puntaje_total
        
    def procesar_ronda(self, entrada_longitud: str):
        self._ronda += 1
        print(f"\n--- RONDA {self._ronda} ---")
        
        if not entrada_longitud.strip().isdigit():
            cofre_penal = CofreMaldito()
            self._puntaje_total += cofre_penal.puntos
            print(f"[ERROR DE ENTRADA]: '{entrada_longitud}' no es un número entero válido.")
            print(cofre_penal.abrir_cofre())
            raise DatoNoNumericoError(f"Se esperaba un número entero pero se recibió: '{entrada_longitud}'")
            
        longitud = int(entrada_longitud)
        
        if longitud < 8:
            cofre_penal = CofreMaldito()
            self._puntaje_total += cofre_penal.puntos
            print(f"[REGLA INCUMPLIDA]: La longitud ({longitud}) es inferior al mínimo obligatorio (8).")
            print(cofre_penal.abrir_cofre())
            raise LongitudInvalidaError(f"La longitud {longitud} es inválida. Debe ser >= 8.")
            
        obj_pass = Contrasena(longitud)
        password_generada = obj_pass.generar_aleatoria()
        
        print(f"--> Contraseña Generada con Éxito: {password_generada}")
        print(f"--> Verificación: Longitud {len(password_generada)} | Caracteres Únicos: {len(set(password_generada))}")
        
        ClaseCofreElegido = random.choice(self._cofres_positivos)
        cofre_obtenido = ClaseCofreElegido()
        self._puntaje_total += cofre_obtenido.puntos
        
        print(cofre_obtenido.abrir_cofre())
        print(f"--> Puntaje Acumulado Actual: {self._puntaje_total} pts")

    def iniciar_juego_interactivo(self):
        print("=" * 75)
        print("         ¡BIENVENIDO AL JUEGO INTERACTIVO: CAZADOR DE CONTRASEÑAS!         ")
        print("= UNAD - Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI) =")
        print("=" * 75)
        
        jugando = True
        while jugando:
            try:
                user_input = input("Ingrese la longitud deseada para la contraseña (o 'salir' para terminar): ")
                if user_input.strip().lower() == "salir":
                    print("\nFinalizando sesión del juego...")
                    jugando = False
                    break
                    
                self.procesar_ronda(user_input)
                
            except ErrorCazadorContrasenas as e_cazador:
                print(f"[EXCEPCIÓN PERSONALIZADA CAPTURADA]: {e_cazador}")
                print(f"--> Puntaje Acumulado Actual: {self._puntaje_total} pts")
            except Exception as e_inesperado:
                print(f"[ERROR INESPERADO DEL SISTEMA]: {e_inesperado}")
            finally:
                print("-" * 55)

def ejecutar_demostracion_automatica():
    print("\n>>> INICIANDO HARNESS DE PRUEBAS CONTROLADAS EN CONSOLA <<<\n")
    juego = JuegoCazador()
    
    casos_prueba = [
        ("12", "Caso 1 [Éxito]: Longitud válida de 12 caracteres"),
        ("10", "Caso 2 [Éxito]: Longitud válida de 10 caracteres"),
        ("5",  "Caso 3 [Fallo Controlado]: Longitud inválida < 8"),
        ("ABC", "Caso 4 [Fallo Controlado]: Entrada alfanumérica"),
        ("15", "Caso 5 [Éxito]: Longitud válida de 15 caracteres")
    ]
    
    for entrada, descripcion in casos_prueba:
        print(f"=== PRUEBA: {descripcion} ===")
        try:
            juego.procesar_ronda(entrada)
        except ErrorCazadorContrasenas as err:
            print(f"[CAPTURA DE PRUEBA EXCEPCIÓN]: {err}")
        print("=" * 55)

if __name__ == "__main__":
    ejecutar_demostracion_automatica()
