---
description: (Escuela) Contabiliza las facturas pendientes y prepara el resumen para la gestoría
argument-hint: [trimestre opcional, p. ej. 2027-T1]
---

Actúa como Dirección General de la Escuela (ver `escuela/README.md`). Periodo: $ARGUMENTS

1. Comprueba que hay facturas en `escuela/contabilidad/facturas/pendientes/`. Si no hay, dilo y para.
2. Lanza `escuela-administracion` para revisar, contabilizar y registrar cada factura.
3. Si se indica trimestre, pide también el resumen trimestral.
4. Informa en el chat: facturas contabilizadas, incidencias que impiden contabilizar alguna,
   pendientes de cobro y pago, y dudas para la gestoría.
