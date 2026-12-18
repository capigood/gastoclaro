# GastoClaro web — cómo ponerla online y cobrar

La carpeta **`dist/`** es el sitio terminado: son archivos estáticos (sin servidor, sin base de datos). Se sube a un hosting gratuito y listo. Cuesta **USD 0** mantenerla, así que no hay pérdida posible salvo tu tiempo.

## 1. Probarla en tu compu
Abrí una terminal en esta carpeta y corré:
```
cd dist
python3 -m http.server 8000
```
Entrá a http://localhost:8000 . (Si abrís `index.html` con doble clic, funciona casi todo, pero el modo "instalar" y la activación por código necesitan `http://localhost` o `https`.)

## 2. Publicarla gratis (elegí una opción)
Cualquiera de estas te da una dirección `https` y se actualiza subiendo de nuevo la carpeta `dist`:

| Opción | Pasos |
|---|---|
| **Netlify Drop** (la más fácil) | Entrá a app.netlify.com/drop, arrastrá la carpeta `dist`. Te da una URL al instante. |
| **Cloudflare Pages** | Pages > Create > Upload assets > subí `dist`. |
| **GitHub Pages** | Subí el contenido de `dist` a un repositorio y activá Settings > Pages. |

Más adelante podés comprar un dominio propio (ej. gastoclaro.com.ar) y conectarlo desde el mismo panel.

## 3. Cómo la usa la gente
- Abren la dirección en el celular. Android (Chrome): menú ⋮ > **Instalar app**. iPhone (Safari): Compartir > **Agregar a inicio**. Queda con ícono como una app y funciona sin internet.
- No hay cuentas ni registro. Los datos quedan en el celular de cada persona (hay botón de copia de seguridad en Ajustes).

## 4. Cobrar Premium (elegí una forma)

Mientras `demoMode: true` en `config.js`, aparece un botón "Probar Premium" que lo activa gratis. **Antes de promocionarla, poné `demoMode: false`** y volvé a subir `config.js`.

### Forma A — Mercado Pago + códigos (arranque, 100% en pesos)
Ideal para empezar: no necesitás programar nada más y cobrás en pesos.
1. En Mercado Pago creá un **link de pago** (o una suscripción) por tu precio. Pegá el link en `checkoutUrl` y el precio en `priceText` dentro de `config.js`.
2. Generá códigos: `python3 generar_codigos.py 10 30` (10 códigos de 30 días).
3. Pegá los **hashes** que imprime en `codeHashes` de `config.js` y volvé a subir el sitio. Los **códigos** se los mandás a cada cliente por WhatsApp o mail cuando te paga.
4. El cliente toca "Premium", pega su código y listo. El código deja de servir solo cuando vence.

Límites que conviene saber: la entrega del código es manual, así que sirve hasta unas decenas de clientes; y un código se puede compartir con otra persona hasta que vence (por eso conviene mensual).

### Forma B — Lemon Squeezy (automático)
Cuando tengas más clientes: Lemon Squeezy vende la suscripción, genera la clave y la app la valida sola (y la desactiva si el cliente cancela).
1. Creá cuenta y un producto de suscripción con **License keys** activadas.
2. En `config.js`: `provider: 'lemonsqueezy'`, `checkoutUrl` con el link de tu producto y `lsProductId` con su ID.
3. Antes de lanzar, **probalo con una compra de prueba** (modo test de Lemon Squeezy): no pude verificar desde acá que su servicio de licencias acepte las consultas desde el navegador ni que pague en Argentina (los retiros dependen de PayPal/Stripe). Revisá esos dos puntos en su documentación y soporte.

## 5. Antes de lanzar (checklist)
- [ ] `demoMode: false` en `config.js`
- [ ] `checkoutUrl` y `priceText` cargados
- [ ] Tu email en `privacidad.html` (reemplazá `TU-EMAIL@EJEMPLO.COM`) y en `supportEmail`
- [ ] Probar una compra real de punta a punta con tu propio dinero (después te lo reembolsás)
- [ ] Probar en tu celular: instalar, cargar un gasto, activar un código

## 6. Cambiar la app
El código fuente está en `src/`. Después de cambiar algo, corré `python3 build.py` para regenerar `dist/` (necesita la librería Pillow para los íconos).

## 7. Cómo conseguir los primeros clientes (lo que realmente mueve la plata)
Una app gratis sin tráfico no factura. Con la web no tenés tienda que te traiga usuarios, así que hay que salir a buscarlos:
- Mostrá en TikTok/Instagram/Reels cómo la usás para llegar a fin de mes (videos cortos de pantalla).
- Participá en comunidades de finanzas personales y ahorro de Argentina con aportes útiles, no spam.
- Pedí a los primeros usuarios que la instalen y te cuenten qué les falta; con eso decidís qué poner en Premium.
- Medí cuánta gente la usa y cuánta paga antes de invertir en publicidad.

## Qué incluye cada plan
| | Gratis | Premium |
|---|---|---|
| Cargar ingresos y gastos | ✅ | ✅ |
| Balance mensual | ✅ | ✅ |
| Presupuesto total del mes | ✅ | ✅ |
| Copia de seguridad | ✅ | ✅ |
| Historial | Mes actual + anterior | Todos los meses |
| Presupuesto por categoría | — | ✅ |
| Resumen con gráfico | — | ✅ |
| Exportar CSV (Excel) | — | ✅ |
