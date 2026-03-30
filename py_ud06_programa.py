# =============================================================================
# PROGRAMA: Sistema de alquiler de vehículos — Programación Orientada a Objetos
# MÓDULO:   Python optativo — UD06
# AUTOR:    Esteban Ospina
# FECHA:    Marzo 2026
# =============================================================================
# DESCRIPCIÓN:
#   Modela un sistema de alquiler de vehículos usando POO.
#   Jerarquía de clases:
#     Vehiculo (clase base)
#       ├── Coche     (hereda de Vehiculo)
#       ├── Moto      (hereda de Vehiculo)  ← extra
#       └── Camion    (hereda de Vehiculo)  ← extra
#   SistemaAlquiler   (gestión con lista de vehículos) ← extra
# =============================================================================


# =============================================================================
# CLASE BASE: Vehiculo
# Representa un vehículo genérico con atributos y comportamientos comunes.
# =============================================================================


class Vehiculo:
    """
    Clase base que modela un vehículo genérico.

    Atributos privados (encapsulamiento):
        __marca     (str):  Marca del fabricante
        __modelo    (str):  Nombre del modelo
        __anio      (int):  Año de fabricación
        __disponible (bool): True si está disponible para alquilar

    Los atributos privados (doble guion bajo __) solo son accesibles
    desde dentro de la propia clase, lo que protege la integridad de los datos.
    """

    # Atributo de clase — compartido por todas las instancias
    # Lleva la cuenta del total de vehículos creados
    total_vehiculos = 0

    def __init__(self, marca, modelo, anio):
        """
        Constructor — se ejecuta al crear una nueva instancia.

        Parámetros:
            marca  (str): Marca del vehículo (ej. "Toyota")
            modelo (str): Modelo del vehículo (ej. "Corolla")
            anio   (int): Año de fabricación (ej. 2022)
        """
        # Atributos privados con encapsulamiento (doble guion bajo)
        self.__marca = marca
        self.__modelo = modelo
        self.__anio = anio
        self.__disponible = True  # Por defecto disponible al crear

        # Incrementamos el contador de clase cada vez que se crea un vehículo
        Vehiculo.total_vehiculos += 1

    # -------------------------------------------------------------------------
    # GETTERS — métodos de acceso a los atributos privados
    # Permiten leer los atributos sin exponerlos directamente
    # -------------------------------------------------------------------------

    def get_marca(self):
        """Retorna la marca del vehículo."""
        return self.__marca

    def get_modelo(self):
        """Retorna el modelo del vehículo."""
        return self.__modelo

    def get_anio(self):
        """Retorna el año de fabricación."""
        return self.__anio

    def get_disponible(self):
        """Retorna True si el vehículo está disponible, False si está alquilado."""
        return self.__disponible

    # -------------------------------------------------------------------------
    # SETTERS — métodos de modificación controlada
    # Permiten modificar atributos con validación
    # -------------------------------------------------------------------------

    def set_anio(self, nuevo_anio):
        """
        Actualiza el año de fabricación con validación.
        Solo acepta años entre 1900 y el año actual.
        """
        if 1900 <= nuevo_anio <= 2026:
            self.__anio = nuevo_anio
        else:
            print(f"  ⚠  Año no válido: {nuevo_anio}. No se realizó el cambio.")

    # -------------------------------------------------------------------------
    # MÉTODOS DE NEGOCIO
    # -------------------------------------------------------------------------

    def alquilar(self):
        """
        Marca el vehículo como alquilado (disponible = False).
        Si ya está alquilado, informa al usuario sin cambiar el estado.
        """
        if self.__disponible:
            self.__disponible = False
            print(f"  ✅ {self.__marca} {self.__modelo} alquilado correctamente.")
        else:
            print(f"  ⚠  {self.__marca} {self.__modelo} ya está alquilado.")

    def devolver(self):
        """
        Devuelve el vehículo y lo marca como disponible (disponible = True).
        Si ya estaba disponible, informa sin cambiar el estado.
        """
        if not self.__disponible:
            self.__disponible = True
            print(f"  ✅ {self.__marca} {self.__modelo} devuelto correctamente.")
        else:
            print(f"  ℹ  {self.__marca} {self.__modelo} ya estaba disponible.")

    def mostrar_info(self):
        """
        Imprime la información completa del vehículo.
        Las subclases pueden sobreescribir este método (polimorfismo).
        """
        estado = "Disponible" if self.__disponible else "Alquilado"
        print(f"  {'Marca':<15} {self.__marca}")
        print(f"  {'Modelo':<15} {self.__modelo}")
        print(f"  {'Año':<15} {self.__anio}")
        print(f"  {'Estado':<15} {estado}")

    def __str__(self):
        """
        Representación en cadena del objeto.
        Se llama automáticamente al usar print(objeto) o str(objeto).
        """
        estado = "disponible" if self.__disponible else "alquilado"
        return f"{self.__marca} {self.__modelo} ({self.__anio}) — {estado}"


# =============================================================================
# CLASE HIJA: Coche
# Hereda de Vehiculo y añade el atributo numero_puertas.
# =============================================================================


class Coche(Vehiculo):
    """
    Clase que representa un coche de turismo.
    Hereda todos los atributos y métodos de Vehiculo.

    Atributos adicionales:
        __numero_puertas (int): Número de puertas del coche (2, 3, 4 o 5)
    """

    def __init__(self, marca, modelo, anio, numero_puertas):
        """
        Constructor de Coche.
        Llama al constructor de la clase padre con super() para
        inicializar los atributos heredados.

        Parámetros:
            marca          (str): Marca del coche
            modelo         (str): Modelo del coche
            anio           (int): Año de fabricación
            numero_puertas (int): Número de puertas (2, 3, 4 o 5)
        """
        # super() llama al __init__ de la clase padre (Vehiculo)
        # Evita repetir la inicialización de atributos comunes
        super().__init__(marca, modelo, anio)

        # Atributo privado propio de Coche con encapsulamiento
        self.__numero_puertas = numero_puertas

    def get_numero_puertas(self):
        """Retorna el número de puertas del coche."""
        return self.__numero_puertas

    def mostrar_info(self):
        """
        Sobreescribe mostrar_info() de Vehiculo (polimorfismo).
        Muestra la información del coche incluyendo el número de puertas.
        """
        # Llamamos al método del padre para mostrar los atributos comunes
        super().mostrar_info()
        # Añadimos la información específica de Coche
        print(f"  {'Puertas':<15} {self.__numero_puertas}")


# =============================================================================
# CLASE HIJA: Moto  ← Extra (valoración positiva)
# Hereda de Vehiculo y añade el atributo cilindrada.
# =============================================================================


class Moto(Vehiculo):
    """
    Clase que representa una motocicleta.
    Hereda de Vehiculo y añade la cilindrada en cc.

    Atributos adicionales:
        __cilindrada (int): Cilindrada del motor en centímetros cúbicos
    """

    def __init__(self, marca, modelo, anio, cilindrada):
        """
        Constructor de Moto.

        Parámetros:
            cilindrada (int): Cilindrada en cc (ej. 125, 300, 750)
        """
        super().__init__(marca, modelo, anio)
        self.__cilindrada = cilindrada  # Atributo privado de Moto

    def get_cilindrada(self):
        """Retorna la cilindrada de la moto."""
        return self.__cilindrada

    def mostrar_info(self):
        """Sobreescribe mostrar_info() añadiendo la cilindrada."""
        super().mostrar_info()
        print(f"  {'Cilindrada':<15} {self.__cilindrada} cc")


# =============================================================================
# CLASE HIJA: Camion  ← Extra (valoración positiva)
# Hereda de Vehiculo y añade la carga máxima en toneladas.
# =============================================================================


class Camion(Vehiculo):
    """
    Clase que representa un camión de carga.
    Hereda de Vehiculo y añade la carga máxima.

    Atributos adicionales:
        __carga_maxima_ton (float): Carga máxima permitida en toneladas
    """

    def __init__(self, marca, modelo, anio, carga_maxima_ton):
        """
        Constructor de Camion.

        Parámetros:
            carga_maxima_ton (float): Capacidad de carga en toneladas
        """
        super().__init__(marca, modelo, anio)
        self.__carga_maxima_ton = carga_maxima_ton  # Atributo privado de Camion

    def get_carga_maxima(self):
        """Retorna la carga máxima del camión en toneladas."""
        return self.__carga_maxima_ton

    def mostrar_info(self):
        """Sobreescribe mostrar_info() añadiendo la carga máxima."""
        super().mostrar_info()
        print(f"  {'Carga máx.':<15} {self.__carga_maxima_ton} t")


# =============================================================================
# CLASE: SistemaAlquiler  ← Extra (valoración positiva)
# Gestiona una flota de vehículos con una lista.
# =============================================================================


class SistemaAlquiler:
    """
    Sistema de gestión de la flota de vehículos para alquiler.
    Almacena los vehículos en una lista y ofrece operaciones de consulta.

    Atributos:
        __nombre_empresa (str):   Nombre de la empresa
        __flota          (list):  Lista de objetos Vehiculo (y subclases)
    """

    def __init__(self, nombre_empresa):
        """
        Constructor del sistema de alquiler.

        Parámetros:
            nombre_empresa (str): Nombre de la empresa gestora
        """
        self.__nombre_empresa = nombre_empresa
        self.__flota = []  # Lista vacía al inicio

    def agregar_vehiculo(self, vehiculo):
        """
        Añade un vehículo a la flota.

        Parámetros:
            vehiculo (Vehiculo): Instancia de Vehiculo o cualquier subclase
        """
        self.__flota.append(vehiculo)
        print(f"  ✅ Añadido a la flota: {vehiculo}")

    def mostrar_flota(self):
        """Muestra todos los vehículos de la flota con su estado."""
        print(f"\n  FLOTA DE {self.__nombre_empresa.upper()}")
        print("  " + "─" * 50)
        for i, vehiculo in enumerate(self.__flota, start=1):
            estado = "🟢 Disponible" if vehiculo.get_disponible() else "🔴 Alquilado"
            print(
                f"  {i:>2}. {vehiculo.get_marca():<12} {vehiculo.get_modelo():<15} {estado}"
            )
        print("  " + "─" * 50)

    def vehiculos_disponibles(self):
        """Retorna una lista con solo los vehículos disponibles."""
        # Comprensión de lista filtrando por disponibilidad
        return [v for v in self.__flota if v.get_disponible()]

    def resumen(self):
        """Imprime un resumen estadístico de la flota."""
        total = len(self.__flota)
        disponibles = len(self.vehiculos_disponibles())
        alquilados = total - disponibles

        print(f"\n  RESUMEN DE LA FLOTA")
        print(f"  {'Total vehículos':<22} {total}")
        print(f"  {'Disponibles':<22} {disponibles}")
        print(f"  {'Alquilados':<22} {alquilados}")


# =============================================================================
# BLOQUE PRINCIPAL
# =============================================================================

if __name__ == "__main__":

    print("=" * 55)
    print("   SISTEMA DE ALQUILER DE VEHÍCULOS — UD06")
    print("=" * 55)

    # ── Instanciar objetos ─────────────────────────────────────────────────
    print("\n  [1] CREANDO VEHÍCULOS")
    print("  " + "─" * 50)

    # Dos coches (requisito del enunciado)
    coche1 = Coche("Toyota", "Corolla", 2022, 4)
    coche2 = Coche("Seat", "León", 2021, 5)

    # Extras: moto y camión
    moto1 = Moto("Honda", "CB500F", 2023, 500)
    camion1 = Camion("Volvo", "FH16", 2020, 18.0)

    print(f"  {Vehiculo.total_vehiculos} vehículos registrados en el sistema.")

    # ── Crear sistema de alquiler ──────────────────────────────────────────
    print("\n  [2] CONFIGURANDO SISTEMA DE ALQUILER")
    print("  " + "─" * 50)

    sistema = SistemaAlquiler("AutoRent España")
    sistema.agregar_vehiculo(coche1)
    sistema.agregar_vehiculo(coche2)
    sistema.agregar_vehiculo(moto1)
    sistema.agregar_vehiculo(camion1)

    # ── Mostrar información de cada vehículo ───────────────────────────────
    print("\n  [3] INFORMACIÓN DETALLADA DE CADA VEHÍCULO")

    for vehiculo in [coche1, coche2, moto1, camion1]:
        print("\n  " + "─" * 50)
        print(f"  TIPO: {type(vehiculo).__name__}")
        print("  " + "─" * 50)
        vehiculo.mostrar_info()

    # ── Operaciones de alquiler ────────────────────────────────────────────
    print("\n\n  [4] OPERACIONES DE ALQUILER Y DEVOLUCIÓN")
    print("  " + "─" * 50)

    coche1.alquilar()  # Alquiler correcto
    moto1.alquilar()  # Alquiler correcto
    coche1.alquilar()  # Intento duplicado — debe avisar

    print()
    coche1.devolver()  # Devolución correcta
    coche1.devolver()  # Intento duplicado — debe avisar

    # ── Mostrar flota y resumen ────────────────────────────────────────────
    print("\n  [5] ESTADO DE LA FLOTA")
    sistema.mostrar_flota()
    sistema.resumen()

    # ── Vehículos disponibles ──────────────────────────────────────────────
    print("\n  [6] VEHÍCULOS DISPONIBLES AHORA")
    print("  " + "─" * 50)
    disponibles = sistema.vehiculos_disponibles()
    for v in disponibles:
        print(f"  · {v}")

    print("\n" + "=" * 55)
    print("  Programa completado.")
    print("=" * 55)
