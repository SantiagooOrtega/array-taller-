class Taller:
    def __init__(self):
        # Punto 1a
        self.materias = ["matematicas", "fisica", "quimica", "historia", "arte"]
        
        # Punto 1b
        self.matriz = [
            [2, 4, 6],
            [8, 10, 12],
            [14, 16, 18]
        ]
    
    # Punto 2a
    def punto2a(self):
        print(self.materias[1])
    
    # Punto 2b
    def punto2b(self):
        print(self.matriz[1][1])
    
    # Punto 3a
    def punto3a(self):
        self.materias.insert(2, "estructura de datos")
        print(self.materias)
    
    # Punto 3b
    def punto3b(self):
        self.matriz[2].pop(2)
        print(self.matriz)
    
    # Punto 4a - CORREGIDO: ahora DEVUELVE el índice
    def punto4a(self):
        for i in range(len(self.materias)):
            if self.materias[i] == "estructura de datos":
                return i
    
    # Punto 4b - CORREGIDO: ahora DEVUELVE el índice
    def punto4b(self):
        x = 10
        for j in range(len(self.matriz[1])):
            if self.matriz[1][j] == x:
                return j

# Crear objeto
taller = Taller()

# Ejecutar metodos
taller.punto2a()
taller.punto2b()
taller.punto3a()
taller.punto3b()
print(taller.punto4a())
print(taller.punto4b())
