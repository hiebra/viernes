package es.aeat.dit.adu.adtr;

import java.math.BigDecimal;
import java.math.RoundingMode;

/**
 * Calcula la cuota de un impuesto con tres tramos progresivos.
 *
 * <ul>
 *   <li>Hasta 10.000: 10 %</li>
 *   <li>De 10.000 a 30.000: 20 %</li>
 *   <li>Más de 30.000: 30 %</li>
 * </ul>
 *
 * La cuota se redondea a dos decimales, con redondeo HALF_UP.
 */
public class TarifaImpuesto {

    private static final BigDecimal LIMITE_TRAMO_1 = new BigDecimal("10000");
    private static final BigDecimal LIMITE_TRAMO_2 = new BigDecimal("30000");

    private static final BigDecimal TIPO_TRAMO_1 = new BigDecimal("0.10");
    private static final BigDecimal TIPO_TRAMO_2 = new BigDecimal("0.20");
    private static final BigDecimal TIPO_TRAMO_3 = new BigDecimal("0.30");

    public BigDecimal calcularCuota(BigDecimal base) {
        if (base == null || base.signum() < 0) {
            throw new IllegalArgumentException("La base no puede ser nula ni negativa: " + base);
        }

        BigDecimal cuota = BigDecimal.ZERO;

        BigDecimal enTramo1 = base.min(LIMITE_TRAMO_1);
        cuota = cuota.add(enTramo1.multiply(TIPO_TRAMO_1));

        if (base.compareTo(LIMITE_TRAMO_1) > 0) {
            BigDecimal enTramo2 = base.min(LIMITE_TRAMO_2).subtract(LIMITE_TRAMO_1);
            cuota = cuota.add(enTramo2.multiply(TIPO_TRAMO_2));
        }

        if (base.compareTo(LIMITE_TRAMO_2) > 0) {
            BigDecimal enTramo3 = base.subtract(LIMITE_TRAMO_2);
            cuota = cuota.add(enTramo3.multiply(TIPO_TRAMO_3));
        }

        return cuota.setScale(2, RoundingMode.HALF_UP);
    }

    /**
     * Devuelve el tipo marginal de una base: el tipo del tramo en el que cae.
     * Cada límite pertenece al tramo inferior.
     */
    public BigDecimal tipoMarginal(BigDecimal base) {
        if (base == null || base.signum() < 0) {
            throw new IllegalArgumentException("La base no puede ser nula ni negativa: " + base);
        }

        if (base.compareTo(LIMITE_TRAMO_1) <= 0) {
            return TIPO_TRAMO_1;
        }
        if (base.compareTo(LIMITE_TRAMO_2) <= 0) {
            return TIPO_TRAMO_2;
        }
        return TIPO_TRAMO_3;
    }
}
