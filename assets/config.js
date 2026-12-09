/* ==========================================================================
   Site configuration — the only file you need to edit for integrations.
   Leave a value empty ("") and that feature stays switched off, cleanly.
   ========================================================================== */
window.SITE_CONFIG = {
  /* Where the project inquiry form posts. Paste the endpoint of a free
     Formspree form (https://formspree.io -> New form -> copy the endpoint,
     it looks like https://formspree.io/f/abcdwxyz).
     Until this is filled in, the form opens the visitor's email app with the
     inquiry pre-filled and addressed to contactEmail, so no lead is lost. */
  formEndpoint: "https://script.google.com/macros/s/AKfycbyRfX3fHiuI9nM9ZMnbbBqa18U6yKXeRoBsYw1B7CVrVUaxjOREZrYS-I-XtD-ic-Lp7Q/exec",

  /* Google Analytics 4 measurement ID, e.g. "G-XXXXXXXXXX". */
  ga4: "G-XELF548B2X",

  /* Microsoft Clarity project ID, e.g. "abcdefghij". */
  clarity: "",

  /* Where mailto fallbacks go. */
  contactEmail: "bagouri.ahmed@gmail.com"
};
