// Anker per training, zodat blogs kunnen linken naar /trainingen/#training-<naam>.
// Voorbeeld: "AI-Empowered SAFe® Product Owner / Product Manager"
//   -> "training-ai-empowered-safe-product-owner-product-manager"
export default function trainingId(titel) {
  return 'training-' + titel.toLowerCase().replace(/®/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');
}
