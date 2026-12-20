/* Observación de un uint32_t propio: sin direcciones de terceros ni accesos fuera de límites. */
#include <stdint.h>
#include <inttypes.h>
#include <stdio.h>
#include <string.h>
#include <limits.h>

int main(void) {
    if (CHAR_BIT != 8 || sizeof(uint32_t) != 4) {
        fputs("El ejemplo exige bytes de 8 bits y uint32_t de 4 bytes.\n", stderr);
        return 1;
    }
    uint32_t valor = UINT32_C(0x12345678);
    unsigned char bytes[sizeof valor];
    memcpy(bytes, &valor, sizeof valor);
    printf("Valor: 0x%08" PRIx32 "\n", valor);
    printf("Representación nativa:");
    for (size_t i = 0; i < sizeof bytes; ++i) {
        printf(" %02x", (unsigned int)bytes[i]);
    }
    putchar('\n');
    uint8_t pequeno = UINT8_MAX;
    uint8_t reducido = (uint8_t)(pequeno + 1u);
    printf("Reducción explícita a 8 bits: %u\n", (unsigned int)reducido);
    return 0;
}
