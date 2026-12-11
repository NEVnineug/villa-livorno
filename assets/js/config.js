/* Site settings — edit without touching main.js. */
window.LIVORNO = {
  /* Exely (hopenapi) online booking engine context, as on villa-livorno.com.
     The engine is licensed for the hotel's domain; on other hosts the booking
     page falls back to the request form automatically. */
  bookingEngine: "BE-INT-villa-livorno-com_2025-01-15",
  /* Google Tag Manager container of villa-livorno.com — loaded only on that domain. */
  gtm: "GTM-5ZRBFD69",
  productionHost: "villa-livorno.com",
  /* Optional: URL that accepts a JSON POST with each request-form lead
     (Formspree, Make/Zapier webhook, own backend, Telegram-bot proxy).
     While empty, the guest sends the prepared request via Telegram, Viber,
     e-mail or a call in one tap (the text is copied automatically). */
  formEndpoint: "",
  viber: "+380974892020",
  telegram: "VillaLivorno",
  email: "booking.depart@gmail.com"
};
