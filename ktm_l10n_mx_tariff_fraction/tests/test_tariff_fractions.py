from odoo.tests import TransactionCase, tagged

NEW_FRACTIONS = {
    "3917220302": ("01", "De polipropileno (P.P.), con diámetro inferior o igual a 110 mm (4 pulgadas)."),
    "3917220303": ("01", "De polipropileno (P.P.), con diámetro superior a 110 mm (4 pulgadas), pero inferior o igual a 640 mm (25 pulgadas)."),
    "3917220304": ("01", "De polipropileno cristalino aleatorio resistente a la temperatura."),
    "3917400101": ("01", "De polipropileno (P.P.)."),
    "3917400199": ("01", "Los demás."),
    "3920499903": ("01", "Película rígida metalizada al vacío con recubrimiento de aluminio y laqueada, en rollos, utilizada como insumo para la fabricación de productos de ornato."),
    "8515809103": ("06", "Para soldar por láser, manuales, de 0 a 3000 watts."),
    "8609000101": ("06", "Contenedores estándar de 20' y 40 ' (standard container, carga seca), conforme a la norma ISO 1496-1 : 2013 Serie 1, Parte 1."),
    "8609000199": ("06", "Los demás"),
    "9503000501": ("06", "De longitud inferior o igual a 10 cm, encapsulados, para su inserción en productos de chocolatería y/o confitería."),
    "9503000599": ("06", "Los demás."),
}
PREVIOUS = ("3917220301", "3917400100", "8609000100", "9503000500")


@tagged("post_install", "-at_install")
class TestTariffFractions(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Fraction = cls.env["l10n_mx_edi.tariff.fraction"].with_context(active_test=False)

    def test_new_fractions_exist_once_and_active(self):
        for code, (uom_code, name) in NEW_FRACTIONS.items():
            with self.subTest(code=code):
                records = self.Fraction.search([("code", "=", code)])
                self.assertEqual(len(records), 1, f"{code} must exist exactly once")
                self.assertTrue(records.active)
                self.assertEqual(records.uom_code, uom_code)
                self.assertEqual(records.name, name)

    def test_no_duplicated_codes(self):
        for code in NEW_FRACTIONS:
            with self.subTest(code=code):
                self.assertEqual(self.Fraction.search_count([("code", "=", code)]), 1)

    def test_previous_fractions_exist_and_are_active(self):
        # The SAT catComExt catalog still only accepts these codes (PAC error CCE161
        # on the new ones), so they must stay selectable.
        for code in PREVIOUS:
            with self.subTest(code=code):
                records = self.Fraction.search([("code", "=", code)])
                self.assertEqual(len(records), 1, f"{code} must still exist")
                self.assertTrue(records.active, f"{code} must be active")
