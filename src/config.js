/*
  CONFIGURACIÓN DE GASTOCLARO — editá solo este archivo.

  Mientras demoMode sea true, cualquiera puede activar "Premium de prueba" con un botón.
  ANTES DE PUBLICAR PARA CLIENTES: poné demoMode en false.
*/
window.GC_CONFIG = {
  demoMode: true,

  // Cómo se valida el pago: 'codes' (manual, sirve con Mercado Pago) o 'lemonsqueezy' (automático).
  provider: 'codes',

  // Link donde el cliente paga (link de pago de Mercado Pago, página de Lemon Squeezy, etc.).
  checkoutUrl: '',

  // Texto del precio que se muestra en la pantalla Premium.
  priceText: 'ARS 2.500 por mes',

  // --- provider 'codes' ---
  // Pegá acá los hashes que imprime generar_codigos.py (los códigos en sí NO van acá).
  codeHashes: [],

  // --- provider 'lemonsqueezy' ---
  // ID numérico de tu producto en Lemon Squeezy (evita que sirvan claves de otro producto).
  lsProductId: '',

  // Email de contacto que se muestra en Ajustes (opcional).
  supportEmail: ''
};
