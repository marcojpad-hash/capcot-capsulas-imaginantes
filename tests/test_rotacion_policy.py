import datetime
import sys
import unittest
from pathlib import Path
from unittest import mock
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import registro_editorial
import rotacion


class RotacionPolicyTests(unittest.TestCase):
    def setUp(self):
        self.policy = {
            "estado": "CARGADA",
            "ventanas_activas": [
                {"id": "manana", "inicio": "06:30", "fin": "07:30"},
                {"id": "tarde", "inicio": "16:30", "fin": "18:00"},
            ],
            "ventanas_en_prueba": [{"id": "mediodia", "inicio": "13:00", "fin": "14:30"}],
        }
        self.calendar = {"estado": "CARGADO", "ocupaciones": []}
        self.policy_patch = mock.patch.object(
            registro_editorial, "politica_horaria", side_effect=lambda fecha: self.policy
        )
        self.calendar_patch = mock.patch.object(
            registro_editorial, "calendario_principal", side_effect=lambda fecha: self.calendar
        )
        self.publications_patch = mock.patch.object(rotacion, "publicaciones", return_value=[])
        self.policy_patch.start()
        self.calendar_patch.start()
        self.publications_patch.start()

    def tearDown(self):
        self.policy_patch.stop()
        self.calendar_patch.stop()
        self.publications_patch.stop()

    def test_only_active_main_windows_are_assignable(self):
        self.calendar["ocupaciones"] = [{"slot_local": "07:00", "project_id": "main_plan_morning"}]
        now = datetime.datetime(2026, 11, 29, 8, 0, tzinfo=ZoneInfo("America/Mexico_City"))
        local, utc, window_id = rotacion.hora_publicacion("2026-11-29", ahora=now, semilla=7)
        self.assertEqual(window_id, "tarde")
        assigned = datetime.datetime.fromisoformat(local)
        self.assertGreaterEqual(assigned.hour * 60 + assigned.minute, 16 * 60 + 30)
        self.assertLess(assigned.hour * 60 + assigned.minute, 18 * 60)

    def test_main_plan_occupancy_blocks_both_active_windows(self):
        self.calendar["ocupaciones"] = [
            {"slot_local": "07:00", "project_id": "main_plan_morning"},
            {"slot_local": "17:00", "project_id": "main_plan_afternoon"},
        ]
        now = datetime.datetime(2026, 11, 29, 6, 0, tzinfo=ZoneInfo("America/Mexico_City"))
        self.assertEqual(rotacion.hora_publicacion("2026-11-29", ahora=now, semilla=7), (None, None, None))

    def test_unavailable_policy_fails_closed(self):
        self.policy["estado"] = "POLITICA_NO_DISPONIBLE"
        self.assertEqual(rotacion.hora_publicacion("2026-11-29"), (None, None, None))

    def test_unavailable_calendar_fails_closed(self):
        self.calendar["estado"] = "NO_DISPONIBLE"
        self.assertEqual(rotacion.hora_publicacion("2026-11-29"), (None, None, None))

    def test_daily_cap_counts_main_calendar_before_accepting_another_capsule(self):
        self.calendar["ocupaciones"] = [
            {"slot_local": f"0{i}:00", "project_id": f"main_plan_{i}"} for i in range(5)
        ]
        with mock.patch.object(
            rotacion, "hecha_hoy",
            return_value=[
                {"project_id": f"main_plan_{i}", "origen": "desconocido", "_source": "main_plan"}
                for i in range(5)
            ],
        ):
            with self.assertRaises(SystemExit) as raised:
                rotacion.exigir_cupo("2026-11-29", origen="propia")
        self.assertIn("LÍMITE DURO", str(raised.exception))


    def test_unknown_main_origin_counts_conservatively_against_own_cap(self):
        self.calendar["ocupaciones"] = [
            {"slot_local": "07:00", "project_id": "main_plan_unknown"}
        ]
        with mock.patch.object(
            rotacion, "hecha_hoy",
            return_value=[
                {"project_id": "own_a", "origen": "propia", "_source": "rotacion"},
                {"project_id": "own_b", "origen": "propia", "_source": "rotacion"},
                {"project_id": "main_plan_unknown", "origen": "desconocido", "_source": "main_plan"},
            ],
        ):
            with self.assertRaises(SystemExit) as raised:
                rotacion.exigir_cupo("2026-11-29", origen="propia")
        self.assertIn("Máximo 2 propias", str(raised.exception))


if __name__ == "__main__":
    unittest.main()
