"""CPU didáctica: registros de 8 bits, RAM simulada y un límite de pasos."""
from dataclasses import dataclass, field


@dataclass
class CPU:
    registros: dict[str, int] = field(default_factory=lambda: {"A": 0, "B": 0})
    memoria: list[int] = field(default_factory=lambda: [0] * 8)
    pc: int = 0
    detenida: bool = False

    def registro(self, nombre: str) -> int:
        if nombre not in self.registros:
            raise ValueError("registro no válido")
        return self.registros[nombre]

    def direccion(self, n: int) -> int:
        if type(n) is not int or not 0 <= n < len(self.memoria):
            raise ValueError("dirección fuera de RAM simulada")
        return n

    def paso(self, programa: list[tuple]) -> None:
        if self.detenida:
            raise ValueError("CPU detenida")
        if not 0 <= self.pc < len(programa):
            raise ValueError("PC fuera del programa")
        instruccion = programa[self.pc]
        if not isinstance(instruccion, tuple) or not instruccion:
            raise ValueError("instrucción inválida")
        op, *args = instruccion
        if op == "MOV" and len(args) == 2:
            r, v = args
            self.registro(r)
            if type(v) is not int or not 0 <= v <= 255:
                raise ValueError("inmediato fuera de 8 bits")
            self.registros[r] = v
        elif op == "ADD" and len(args) == 2:
            destino, fuente = args
            self.registros[destino] = (self.registro(destino) + self.registro(fuente)) & 0xFF
        elif op == "STORE" and len(args) == 2:
            pos, r = args
            self.memoria[self.direccion(pos)] = self.registro(r)
        elif op == "LOAD" and len(args) == 2:
            r, pos = args
            self.registro(r)
            self.registros[r] = self.memoria[self.direccion(pos)]
        elif op == "JMP" and len(args) == 1:
            destino = args[0]
            if type(destino) is not int or not 0 <= destino < len(programa):
                raise ValueError("salto fuera del programa")
            self.pc = destino
            return
        elif op == "HALT" and not args:
            self.detenida = True
            return
        else:
            raise ValueError("instrucción u operandos inválidos")
        self.pc += 1

    def ejecutar(self, programa: list[tuple], max_pasos: int = 100) -> list[dict]:
        if type(max_pasos) is not int or max_pasos < 1:
            raise ValueError("límite de pasos inválido")
        traza = []
        for _ in range(max_pasos):
            if self.detenida:
                return traza
            pc = self.pc
            self.paso(programa)
            traza.append({"pc": pc, "registros": self.registros.copy(), "ram": self.memoria.copy()})
        if not self.detenida:
            raise RuntimeError("límite de pasos alcanzado")
        return traza


def main():
    programa = [("MOV", "A", 5), ("MOV", "B", 7), ("ADD", "A", "B"), ("STORE", 0, "A"), ("HALT",)]
    cpu = CPU()
    for estado in cpu.ejecutar(programa):
        print(estado)
    print("Resultado:", cpu.memoria[0])


if __name__ == "__main__":
    main()
