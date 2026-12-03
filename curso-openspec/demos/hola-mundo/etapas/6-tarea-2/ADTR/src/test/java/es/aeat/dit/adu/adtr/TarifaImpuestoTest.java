package es.aeat.dit.adu.adtr;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.math.BigDecimal;
import org.junit.jupiter.api.Test;

class TarifaImpuestoTest {

    private final TarifaImpuesto tarifa = new TarifaImpuesto();

    @Test
    void soloPrimerTramo() {
        assertEquals(new BigDecimal("500.00"), tarifa.calcularCuota(new BigDecimal("5000")));
    }

    @Test
    void dosTramos() {
        // 10.000 al 10 % + 10.000 al 20 %
        assertEquals(new BigDecimal("3000.00"), tarifa.calcularCuota(new BigDecimal("20000")));
    }

    @Test
    void tresTramos() {
        // 10.000 al 10 % + 20.000 al 20 % + 20.000 al 30 %
        assertEquals(new BigDecimal("11000.00"), tarifa.calcularCuota(new BigDecimal("50000")));
    }

    @Test
    void redondeoADosDecimales() {
        // 1.234,565 al 10 % = 123,4565, que se redondea a 123,46
        assertEquals(new BigDecimal("123.46"), tarifa.calcularCuota(new BigDecimal("1234.565")));
    }

    @Test
    void baseNegativa() {
        assertThrows(IllegalArgumentException.class, () -> tarifa.calcularCuota(new BigDecimal("-1")));
    }

    @Test
    void tipoMarginalEnElPrimerTramo() {
        assertEquals(new BigDecimal("0.10"), tarifa.tipoMarginal(new BigDecimal("5000")));
    }

    @Test
    void tipoMarginalEnElLimiteDeUnTramo() {
        // El límite pertenece al tramo inferior
        assertEquals(new BigDecimal("0.10"), tarifa.tipoMarginal(new BigDecimal("10000")));
    }

    @Test
    void tipoMarginalEnElTercerTramo() {
        assertEquals(new BigDecimal("0.30"), tarifa.tipoMarginal(new BigDecimal("30000.01")));
    }

    @Test
    void tipoMarginalDeUnaBaseNegativa() {
        assertThrows(IllegalArgumentException.class, () -> tarifa.tipoMarginal(new BigDecimal("-1")));
    }
}
