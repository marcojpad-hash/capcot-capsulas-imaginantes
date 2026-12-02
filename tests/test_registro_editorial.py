import datetime
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import registro_editorial


class RegistroEditorialTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old_root = registro_editorial.ROOT
        registro_editorial.ROOT = Path(self.tmp.name)
        (registro_editorial.ROOT / "data").mkdir()
        (registro_editorial.ROOT / "proyectos").mkdir()
        (registro_editorial.ROOT / "cola" / "entrada").mkdir(parents=True)
        self.main_horarios_content = None
        self.main_plan_content = ""
        self.main_tree_paths = {}
        self.main_files = {}

        def fake_main_file(path):
            if path in self.main_files:
                return json.dumps(self.main_files[path], ensure_ascii=False), f"test-{path}", None
            if path == "data/publicaciones.json":
                return "[]", "test-publicaciones-sha", None
            if path == "data/rotacion.json":
                return "[]", "test-rotacion-sha", None
            if path == "data/estilos_usados.json":
                return "[]", "test-estilos-sha", None
            if path == "data/horarios.json":
                if self.main_horarios_content is not None:
                    return json.dumps(self.main_horarios_content, ensure_ascii=False), "test-horarios-sha", None
                local = registro_editorial.ROOT / "data" / "horarios.json"
                if local.is_file():
                    return local.read_text(encoding="utf-8"), "test-horarios-sha", None
                return None, None, "fixture data/horarios.json missing"
            if path.startswith("planes/"):
                return self.main_plan_content, "test-plan-sha", None
            return None, None, f"unexpected path: {path}"

        self.main_fetch_patch = mock.patch.object(
            registro_editorial, "_fetch_main_file", side_effect=fake_main_file
        )
        self.main_fetch_mock = self.main_fetch_patch.start()
        self.main_tree_patch = mock.patch.object(
            registro_editorial, "_fetch_main_tree",
            side_effect=lambda: (self.main_tree_paths, "test-tree-sha", None),
        )
        self.main_tree_patch.start()

    def tearDown(self):
        self.main_tree_patch.stop()
        self.main_fetch_patch.stop()
        registro_editorial.ROOT = self.old_root
        self.tmp.cleanup()

    def write_json(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")

    def test_reconciles_queue_and_project_when_data_is_stale(self):
        rotacion = [{"fecha": "2026-10-28", "project_id": "2026-10-28_old", "tema": "tema viejo", "estilo": "ukiyo_e"}]
        topics = {"2026-10-28": [{"tema": "tema viejo", "project_id": "2026-10-28_old"}]}
        rot_path = registro_editorial.ROOT / "data" / "rotacion.json"
        topics_path = registro_editorial.ROOT / "data" / "temas_del_dia.json"
        self.write_json(rot_path, rotacion)
        self.write_json(topics_path, topics)
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-10-30_arqueas" / "storyboard.json",
            {"project_id": "2026-10-30_arqueas", "title": "Arqueas", "estilo_id": "microscopio_psicodelico",
             "estructura": "pregunta", "scenes": [{"duration_seconds": 80}], "cortinilla_fuentes": {"duration_seconds": 6}}
        )
        self.write_json(
            registro_editorial.ROOT / "cola" / "entrada" / "2026-10-31_aves.json",
            {"project_id": "2026-10-31_aves", "title": "Pardelas", "trend_source": {"termino": "reloj solar de pardelas"},
             "estilo_id": "papel_rasgado_capas", "estructura": "historia", "audio": {"music_asset": "sintetico:pizzicato"},
             "scenes": [{"duration_seconds": 78}], "cortinilla_fuentes": {"duration_seconds": 6}}
        )

        day = registro_editorial.registros_dia("2026-10-31")
        self.assertEqual(len(day), 1)
        self.assertEqual(day[0]["project_id"], "2026-10-31_aves")
        self.assertEqual(day[0]["estilo"], "papel_rasgado_capas")
        self.assertEqual(day[0]["cama"], "pizzicato")
        self.assertEqual(registro_editorial.temas_dia("2026-10-31")[0]["tema"], "reloj solar de pardelas")
        self.assertEqual(json.loads(rot_path.read_text(encoding="utf-8")), rotacion)
        self.assertEqual(json.loads(topics_path.read_text(encoding="utf-8")), topics)

    def test_external_origin_survives_project_and_output_copies(self):
        sb = {
            "project_id": "2026-10-31_external",
            "title": "External package",
            "trend_source": {"termino": "external topic"},
            "estilo_id": "papel_rasgado_capas",
            "estructura": "historia",
            "scenes": [{"duration_seconds": 78}],
            "cortinilla_fuentes": {"duration_seconds": 6},
        }
        self.write_json(
            registro_editorial.ROOT / "cola" / "entrada" / "2026-10-31_external.json",
            sb,
        )
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-10-31_external" / "storyboard.json",
            sb,
        )
        self.write_json(
            registro_editorial.ROOT / "salidas" / "2026-10-31_external" / "storyboard.json",
            sb,
        )
        day = registro_editorial.registros_dia("2026-10-31")
        self.assertEqual(len(day), 1)
        self.assertEqual(day[0]["origen"], "externa")

    def test_deduplicates_same_project_across_queue_and_rotation(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "rotacion.json",
            [{"fecha": "2026-10-31", "project_id": "2026-10-31_aves", "tema": "Pardelas", "estructura": "historia"}]
        )
        self.write_json(
            registro_editorial.ROOT / "cola" / "entrada" / "2026-10-31_aves.json",
            {"project_id": "2026-10-31_aves", "title": "Pardelas", "estilo_id": "papel_rasgado_capas",
             "scenes": [{"duration_seconds": 78}], "cortinilla_fuentes": {"duration_seconds": 6}}
        )
        day = registro_editorial.registros_dia("2026-10-31")
        self.assertEqual(len(day), 1)
        self.assertEqual(day[0]["estructura"], "historia")
        self.assertEqual(day[0]["estilo"], "papel_rasgado_capas")


    def test_includes_blocked_storyboards_in_rotation(self):
        self.write_json(
            registro_editorial.ROOT / "cola" / "bloqueados" / "2026-11-07_clavo" / "storyboard.json",
            {
                "project_id": "2026-11-07_clavo",
                "title": "Clavo de cocina",
                "estilo_id": "linograbado",
                "estructura": "historia",
                "audio": {"cama_musical": "sintetico:pizzicato"},
                "scenes": [{"duration_seconds": 78}],
                "cortinilla_fuentes": {"duration_seconds": 6},
            },
        )
        day = registro_editorial.registros_dia("2026-11-07")
        self.assertEqual(len(day), 1)
        self.assertEqual(day[0]["project_id"], "2026-11-07_clavo")
        self.assertEqual(day[0]["_source"], "bloqueado")
        self.assertEqual(day[0]["origen"], "externa")
        self.assertEqual(day[0]["estilo"], "linograbado")
        self.assertEqual(day[0]["cama"], "pizzicato")
        self.assertEqual(
            registro_editorial.temas_dia("2026-11-07")[0]["tema"],
            "clavo de cocina",
        )



    def test_includes_flat_blocked_storyboards_in_rotation(self):
        self.write_json(
            registro_editorial.ROOT / "cola" / "bloqueados" / "2026-11-07_clavo.json",
            {
                "project_id": "2026-11-07_clavo",
                "title": "Clavo de cocina",
                "estilo_id": "linograbado",
                "estructura": "historia",
                "audio": {"cama_musical": "sintetico:pizzicato"},
                "scenes": [{"duration_seconds": 78}],
                "cortinilla_fuentes": {"duration_seconds": 6},
            },
        )
        day = registro_editorial.registros_dia("2026-11-07")
        self.assertEqual(len(day), 1)
        self.assertEqual(day[0]["project_id"], "2026-11-07_clavo")
        self.assertEqual(day[0]["_source"], "bloqueado")
        self.assertEqual(day[0]["origen"], "externa")
        self.assertEqual(day[0]["estilo"], "linograbado")
        self.assertEqual(day[0]["cama"], "pizzicato")
        self.assertEqual(
            registro_editorial.temas_dia("2026-11-07")[0]["tema"],
            "clavo de cocina",
        )



    def test_finds_storyboards_more_than_one_directory_level_deep(self):
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-20_nested" / "archive" / "review" / "storyboard.json",
            {
                "project_id": "2026-11-20_nested",
                "title": "Nested storyboard",
                "estilo_id": "linograbado",
                "scenes": [{"duration_seconds": 78}],
                "cortinilla_fuentes": {"duration_seconds": 6},
            },
        )
        rows = registro_editorial.registros_dia("2026-11-20")
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["project_id"], "2026-11-20_nested")
        self.assertEqual(rows[0]["_source"], "proyecto")
        self.assertEqual(
            rows[0]["_path"],
            "proyectos/2026-11-20_nested/archive/review/storyboard.json",
        )

    def test_handoff_markers_are_listed_separately_and_never_confirm_receipt(self):
        self.write_json(
            registro_editorial.ROOT / "handoffs" / "grok_inbox" / "2026-11-20_robot.json",
            {
                "event": "capcot.package.ready",
                "status": "pending",
                "project_id": "2026-11-20_robot",
                "branch": "main",
                "commit_sha": "abc123",
                "package_path": "cola/entrada/2026-11-20_robot/",
            },
        )
        self.assertEqual(registro_editorial.registros_dia("2026-11-20"), [])
        markers = registro_editorial.handoffs_grok_inbox()
        self.assertEqual(len(markers), 1)
        self.assertEqual(markers[0]["status"], "pending")
        self.assertFalse(markers[0]["receipt_confirmed"])
        self.assertEqual(markers[0]["project_id"], "2026-11-20_robot")
        self.assertEqual(
            markers[0]["receipt_rule"],
            "Solo cola/estado/<project_id>.json confirma recepción Grok.",
        )



    def test_slot_occupancy_reports_project_target_slot(self):
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-21_nuevo" / "storyboard.json",
            {
                "project_id": "2026-11-21_nuevo",
                "fecha_objetivo": "2026-11-21",
                "slot_local": "17:00",
                "title": "Tema nuevo",
                "publicacion": {"status": "PENDIENTE_DECISION_GROK"},
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        self.assertEqual(len(result["ocupaciones"]), 1)
        row = result["ocupaciones"][0]
        self.assertEqual((row["fecha"], row["slot_local"]), ("2026-11-21", "17:00"))
        self.assertEqual(row["estado_evidencia"], "PROPUESTA_EN_PROYECTOS")
        self.assertEqual(result["conflictos"], [])

    def test_slot_occupancy_converts_utc_publication_to_local_slot(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "publicaciones.json",
            [{
                "fecha": "2026-11-21",
                "project_id": "2026-11-21_publicado",
                "publishAt_utc": "2026-11-21T19:30:00Z",
                "hora_local": "2026-11-21 13:30 (America/Mexico_City)",
                "yt_id": "video123",
            }],
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        row = result["ocupaciones"][0]
        self.assertEqual(row["slot_local"], "13:30")
        self.assertEqual(row["estado_evidencia"], "PUBLICADO_O_ID_REGISTRADO")
        self.assertEqual(row["video_id"], "video123")

    def test_slot_occupancy_detects_cross_project_conflict(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "publicaciones.json",
            [{
                "fecha": "2026-11-21",
                "project_id": "2026-11-21_publicado",
                "hora_local": "2026-11-21 13:30 (America/Mexico_City)",
                "yt_id": "video123",
            }],
        )
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-21_borrador" / "storyboard.json",
            {
                "project_id": "2026-11-21_borrador",
                "fecha_objetivo": "2026-11-21",
                "slot_local": "13:30",
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        self.assertEqual(len(result["conflictos"]), 1)
        self.assertEqual(
            result["conflictos"][0]["project_ids"],
            ["2026-11-21_borrador", "2026-11-21_publicado"],
        )

    def test_slot_occupancy_flags_inconsistent_slots_for_same_project(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "publicaciones.json",
            [{
                "fecha": "2026-11-21",
                "project_id": "2026-11-21_mismo",
                "hora_local": "2026-11-21 13:30 (America/Mexico_City)",
                "yt_id": "video123",
            }],
        )
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-21_mismo" / "programacion.json",
            {
                "project_id": "2026-11-21_mismo",
                "publish_at": "2026-11-22T01:00:00Z",
                "hora_cdmx": "19:00",
                "estado": "programado_para_publicar",
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        self.assertEqual(len(result["discrepancias_por_project_id"]), 1)
        self.assertEqual(
            result["discrepancias_por_project_id"][0]["slots"],
            [
                {"fecha": "2026-11-21", "slot_local": "13:30"},
                {"fecha": "2026-11-21", "slot_local": "19:00"},
            ],
        )

    def test_slot_occupancy_keeps_blocked_evidence_without_counting_it_as_publication(self):
        self.write_json(
            registro_editorial.ROOT / "cola" / "bloqueados" / "2026-11-21_bloqueado" / "storyboard.json",
            {
                "project_id": "2026-11-21_bloqueado",
                "fecha_objetivo": "2026-11-21",
                "slot_local": "23:30",
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        self.assertEqual(result["ocupaciones"][0]["estado_evidencia"], "BLOQUEADO")
        self.assertIsNone(result["ocupaciones"][0]["video_id"])


    def test_slot_occupancy_reports_timestamp_mismatch_and_ignores_date_only(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "publicaciones.json",
            [
                {
                    "fecha": "2026-11-21",
                    "project_id": "2026-11-21_mismatch",
                    "hora_local": "2026-11-21 13:30 (America/Mexico_City)",
                    "publishAt_utc": "2026-11-21T20:00:00Z",
                    "yt_id": "video123",
                },
                {
                    "fecha": "2026-11-21",
                    "project_id": "2026-11-21_date_only",
                    "publish_at": "2026-11-21",
                },
            ],
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        self.assertEqual(len(result["ocupaciones"]), 1)
        self.assertEqual(result["ocupaciones"][0]["slot_local"], "13:30")
        self.assertTrue(result["ocupaciones"][0]["timestamp_mismatch"])
        self.assertEqual(len(result["inconsistencias_timestamp"]), 1)

    def test_slot_occupancy_reads_nested_youtube_schedule(self):
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-17_nuevo" / "programacion.json",
            {
                "project_id": "2026-11-17_nuevo",
                "slot": "dato del día 2026-11-17 23:30 CDMX",
                "youtube": {
                    "video_id": "abc123",
                    "privacyStatus": "private",
                    "publishAt": "2026-11-18T05:30:00Z",
                },
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-17")
        row = result["ocupaciones"][0]
        self.assertEqual(row["video_id"], "abc123")
        self.assertEqual(row["slot_local"], "23:30")
        self.assertEqual(row["estado_evidencia"], "PROGRAMADO_CON_VIDEO_ID")

    def test_slot_occupancy_reads_nested_published_video_record(self):
        self.write_json(
            registro_editorial.ROOT / "salidas" / "2026-11-16_publicado" / "publicacion.json",
            {
                "project_id": "2026-11-16_publicado",
                "resultado": {
                    "youtube": {
                        "kind": "youtube#video",
                        "id": "video456",
                        "snippet": {"publishedAt": "2026-11-16T13:00:23Z"},
                    }
                },
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-16")
        row = result["ocupaciones"][0]
        self.assertEqual(row["video_id"], "video456")
        self.assertEqual(row["slot_local"], "07:00")
        self.assertEqual(row["estado_evidencia"], "PUBLICACION_REGISTRADA")

    def test_slot_occupancy_checks_referenced_media_in_repository_tree(self):
        project_dir = registro_editorial.ROOT / "proyectos" / "2026-11-22_media"
        self.write_json(
            project_dir / "storyboard.json",
            {
                "project_id": "2026-11-22_media",
                "fecha_objetivo": "2026-11-22",
                "slot_local": "13:30",
                "asset_filename": "capsula.mp4",
                "export": {"filename": "capsula.mp4"},
            },
        )
        missing = registro_editorial.ocupacion_slots("2026-11-22")["ocupaciones"][0]
        self.assertEqual(missing["media_status"], "MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO")
        (project_dir / "capsula.mp4").write_bytes(b"test")
        verified = registro_editorial.ocupacion_slots("2026-11-22")["ocupaciones"][0]
        self.assertEqual(verified["media_status"], "VERIFICADOS_EN_REPOSITORIO")
        self.assertEqual(verified["missing_media_references"], [])


    def test_slot_occupancy_checks_scene_level_media_reference(self):
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-22_scene-media" / "storyboard.json",
            {
                "project_id": "2026-11-22_scene-media",
                "fecha_objetivo": "2026-11-22",
                "slot_local": "19:00",
                "scenes": [{"asset_filename": "scene_001.png"}],
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-22")
        row = result["ocupaciones"][0]
        self.assertEqual(row["missing_media_references"], ["scene_001.png"])
        self.assertEqual(row["media_status"], "MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO")


    def test_slot_occupancy_reads_daily_schedule_snapshots_and_skips_empty_slots(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "horario_2026-11-11.json",
            {
                "fecha": "2026-11-11",
                "slots": [
                    {
                        "hora": "07:00",
                        "id": "2026-11-06_kids-ballena-azul-corazon",
                        "estado": "publicado_yt_tt",
                        "yt_id": "wbFrlM2e_YE",
                        "yt_published_at": "2026-11-11T13:00:03Z",
                        "mp4": "/workspace/capcot/ballena/capsula.mp4",
                    },
                    {"hora": "23:30", "id": None, "estado": "sin_paquete"},
                ],
                "atrasados_revisados": [
                    {
                        "hora_original": "2026-11-10 17:00",
                        "id": "capsaicina-resub",
                        "estado": "publicado_yt_tt",
                        "yt_id": "K2I_jgugiOU",
                        "yt_published_at": "2026-11-10T23:00:38Z",
                    }
                ],
            },
        )

        rows = registro_editorial.ocupacion_slots()["ocupaciones"]
        by_id = {row["project_id"]: row for row in rows}
        self.assertEqual(
            set(by_id),
            {"2026-11-06_kids-ballena-azul-corazon", "capsaicina-resub"},
        )
        current = by_id["2026-11-06_kids-ballena-azul-corazon"]
        self.assertEqual((current["fecha"], current["slot_local"]), ("2026-11-11", "07:00"))
        self.assertEqual(current["estado_evidencia"], "PUBLICACION_REGISTRADA")
        self.assertEqual(current["video_id"], "wbFrlM2e_YE")
        self.assertEqual(current["media_status"], "MEDIOS_NO_VERIFICADOS_EN_REPOSITORIO")
        late = by_id["capsaicina-resub"]
        self.assertEqual((late["fecha"], late["slot_local"]), ("2026-11-10", "17:00"))
        self.assertEqual(late["video_id"], "K2I_jgugiOU")

    def test_slot_occupancy_classifies_fixed_regular_test_and_outside_windows(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "horarios.json",
            {
                "actualizado": "2026-11-09",
                "zona_horaria": "America/Mexico_City",
                "politica_desde_2026-11-09": {
                    "ventanas": ["06:30-07:30", "16:30-18:00"],
                    "slot_fijo": "23:30 dato del día",
                },
                "ventanas_en_prueba": [
                    {"id": "noche", "inicio": "19:00", "fin": "21:00"}
                ],
            },
        )
        for project_id, slot in (
            ("2026-11-09_fijo", "23:30"),
            ("2026-11-09_regular", "07:00"),
            ("2026-11-09_prueba", "19:30"),
            ("2026-11-09_fuera", "13:30"),
        ):
            self.write_json(
                registro_editorial.ROOT / "proyectos" / project_id / "storyboard.json",
                {"project_id": project_id, "fecha_objetivo": "2026-11-09", "slot_local": slot},
            )

        result = registro_editorial.ocupacion_slots("2026-11-09")
        self.assertEqual(result["politica_horaria"]["fecha_politica"], "2026-11-09")
        rows = {row["project_id"]: row for row in result["ocupaciones"]}
        self.assertEqual(rows["2026-11-09_fijo"]["coincidencia_horaria"], "SLOT_FIJO")
        self.assertEqual(rows["2026-11-09_regular"]["coincidencia_horaria"], "VENTANA_REGULAR")
        self.assertEqual(rows["2026-11-09_prueba"]["coincidencia_horaria"], "VENTANA_EN_PRUEBA")
        self.assertEqual(rows["2026-11-09_fuera"]["coincidencia_horaria"], "FUERA_DE_VENTANA")

    def test_slot_occupancy_exposes_policy_cut_older_than_target_date(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "horarios.json",
            {
                "actualizado": "2026-11-09",
                "politica_desde_2026-11-09": {
                    "ventanas": ["06:30-07:30", "16:30-18:00"],
                    "slot_fijo": "23:30",
                },
            },
        )
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-21_tarde" / "storyboard.json",
            {
                "project_id": "2026-11-21_tarde",
                "fecha_objetivo": "2026-11-21",
                "slot_local": "17:00",
            },
        )
        result = registro_editorial.ocupacion_slots("2026-11-21")
        row = result["ocupaciones"][0]
        self.assertEqual(
            result["politica_horaria"]["estado_frescura"],
            "CORTE_ANTERIOR_A_FECHA_OBJETIVO",
        )
        self.assertEqual(row["coincidencia_horaria"], "VENTANA_REGULAR")
        self.assertEqual(
            row["estado_frescura_horaria"],
            "CORTE_ANTERIOR_A_FECHA_OBJETIVO",
        )


    def test_policy_reads_main_authority_and_keeps_canonical_window_ids(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "horarios.json",
            {"actualizado": "2026-11-09", "politica_desde_2026-11-09": {"ventanas": ["13:30-15:00"]}},
        )
        self.main_horarios_content = {
            "actualizado": "2026-11-23",
            "zona_horaria": "America/Mexico_City",
            "ventanas": [
                {"id": "manana", "inicio": "06:30", "fin": "07:30"},
                {"id": "tarde", "inicio": "16:30", "fin": "18:00"},
            ],
            "ventanas_en_prueba": [{"id": "mediodia", "inicio": "13:00", "fin": "14:30"}],
            "politica_desde_2026-11-23": {
                "ventanas": ["06:30-07:30", "16:30-18:00"],
                "ventanas_en_prueba": [{"id": "mediodia", "inicio": "13:00", "fin": "14:30"}],
                "slot_fijo": "23:30",
            },
        }
        policy = registro_editorial.politica_horaria("2026-11-29")
        self.assertEqual(policy["estado"], "CARGADA")
        self.assertEqual(policy["source_path"], "main:data/horarios.json")
        self.assertEqual(policy["source_blob_sha"], "test-horarios-sha")
        self.assertEqual(
            [(w["id"], w["inicio"], w["fin"]) for w in policy["ventanas_activas"]],
            [("manana", "06:30", "07:30"), ("tarde", "16:30", "18:00")],
        )
        self.assertEqual(policy["ventanas_en_prueba"][0]["id"], "mediodia")
        self.assertEqual(policy["slot_fijo"], "23:30")

    def test_policy_fails_closed_instead_of_using_stale_local_copy(self):
        self.write_json(
            registro_editorial.ROOT / "data" / "horarios.json",
            {"actualizado": "2026-11-09", "politica_desde_2026-11-09": {"ventanas": ["13:30-15:00"]}},
        )
        self.main_fetch_mock.side_effect = lambda path: (
            None, None, "HTTPError: HTTP Error 403: rate limit exceeded"
        )
        policy = registro_editorial.politica_horaria("2026-11-29")
        self.assertEqual(policy["estado"], "POLITICA_NO_DISPONIBLE")
        self.assertEqual(policy["ventanas_activas"], [])
        self.assertIn("403", policy["error"])

    def test_main_calendar_reads_only_requested_day_youtube_column(self):
        self.main_plan_content = """# Parrilla semana 29-nov a 5-dic-2026
| Día | YouTube (Datos y ociosidades) | TikTok | Facebook |
| Dom 29 | 00:30 Voces; 07:00 Shakespeare; 18:00 Lecter | 07:00 Shakespeare | 07:00 Shakespeare |
| Lun 30 | 00:30 Cartas; 01:30 Azar; 07:00 Tiresias; 12:00 Evolución; 18:00 Thomas Harris | 07:00 Tiresias | 07:00 Tiresias |
"""
        calendar = registro_editorial.calendario_principal("2026-11-30")
        self.assertEqual(calendar["estado"], "CARGADO")
        self.assertEqual(calendar["source_path"], "main:planes/2026-11-29_semana.md")
        self.assertEqual(
            [(row["fecha"], row["slot_local"], row["tema"]) for row in calendar["ocupaciones"]],
            [
                ("2026-11-30", "00:30", "Cartas"),
                ("2026-11-30", "01:30", "Azar"),
                ("2026-11-30", "07:00", "Tiresias"),
                ("2026-11-30", "12:00", "Evolución"),
                ("2026-11-30", "18:00", "Thomas Harris"),
            ],
        )

    def test_daily_records_include_main_plan_slots(self):
        self.main_plan_content = """# Parrilla semana 29-nov a 5-dic-2026
| Día | YouTube (Datos y ociosidades) | TikTok | Facebook |
| Lun 30 | 07:00 Tiresias; 18:00 Thomas Harris | 07:00 Tiresias | 07:00 Tiresias |
"""
        rows = registro_editorial.registros_dia("2026-11-30")
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(row["_source"] == "main_plan" for row in rows))
        self.assertEqual(
            {row["tema"] for row in registro_editorial.temas_dia("2026-11-30")},
            {"Tiresias", "Thomas Harris"},
        )

    def test_main_plan_slot_conflicts_are_visible_in_occupancy(self):
        self.main_plan_content = """# Parrilla semana 29-nov a 5-dic-2026
| Día | YouTube (Datos y ociosidades) | TikTok | Facebook |
| Lun 30 | 07:00 Tiresias | 07:00 Tiresias | 07:00 Tiresias |
"""
        self.write_json(
            registro_editorial.ROOT / "proyectos" / "2026-11-30_rapaces" / "storyboard.json",
            {"project_id": "2026-11-30_rapaces", "fecha_objetivo": "2026-11-30",
             "slot_local": "07:00", "title": "Rapaces y clima"},
        )
        result = registro_editorial.ocupacion_slots("2026-11-30")
        conflict = next(
            row for row in result["conflictos"]
            if row["fecha"] == "2026-11-30" and row["slot_local"] == "07:00"
        )
        self.assertIn("2026-11-30_rapaces", conflict["project_ids"])
        self.assertTrue(any(pid.startswith("main_plan_") for pid in conflict["project_ids"]))


    def test_fecha_local_hoy_uses_mexico_city_day_at_utc_boundary(self):
        utc_now = datetime.datetime(
            2026, 11, 30, 2, 17, tzinfo=datetime.timezone.utc
        )
        self.assertEqual(
            registro_editorial.fecha_local_hoy(utc_now),
            "2026-11-29",
        )


    def test_main_programacion_adds_preexisting_project_slot(self):
        project_id = "2026-11-29_narval-doble-helice"
        program_path = f"proyectos/{project_id}/programacion.json"
        storyboard_path = f"proyectos/{project_id}/storyboard.json"
        self.main_plan_content = """# Plan
| Día | YouTube | TikTok | Facebook |
| Dom 29 | 07:00 Otra cápsula | 07:00 Otra cápsula | 07:00 Otra cápsula |
"""
        self.main_tree_paths = {program_path: "program-blob", storyboard_path: "storyboard-blob"}
        self.main_files = {
            program_path: {
                "project_id": project_id,
                "publish_at": "2026-11-29T23:15:00Z",
                "publish_at_cdmx": "2026-11-29 17:15",
                "estado": "programado_paquete",
                "plataforma": ["youtube", "tiktok"],
            },
            storyboard_path: {
                "project_id": project_id,
                "title": "Narval y doble hélice",
                "trend_source": {"termino": "Narval y doble hélice"},
            },
        }
        calendar = registro_editorial.calendario_principal("2026-11-29")
        self.assertEqual(calendar["estado"], "CARGADO")
        package = next(row for row in calendar["ocupaciones"] if row["project_id"] == project_id)
        self.assertEqual(package["slot_local"], "17:15")
        self.assertEqual(package["estado"], "PROCESAMIENTO_PREEXISTENTE_NO_REDISPATCHAR")
        self.assertEqual(package["_source"], "proyecto")
        self.assertIn(f"main:{program_path}", package["source_paths"])

    def test_main_flat_queue_entry_is_included_as_existing_handoff(self):
        project_id = "2026-11-29_paquete-en-cola"
        queue_path = f"cola/entrada/{project_id}.json"
        self.main_plan_content = """# Plan
| Día | YouTube | TikTok | Facebook |
| Dom 29 | 07:00 Otra cápsula | 07:00 Otra cápsula | 07:00 Otra cápsula |
"""
        self.main_tree_paths = {queue_path: "queue-blob"}
        self.main_files = {
            queue_path: {
                "project_id": project_id,
                "fecha_objetivo": "2026-11-29",
                "slot_local": "16:45",
                "title": "Paquete en cola",
                "origen": "externa",
            }
        }
        calendar = registro_editorial.calendario_principal("2026-11-29")
        entry = next(row for row in calendar["ocupaciones"] if row["project_id"] == project_id)
        self.assertEqual(entry["_source"], "cola")
        self.assertEqual(entry["estado"], "EXISTING_QUEUE_ENTRY")
        self.assertEqual(entry["slot_local"], "16:45")

    def test_main_publication_history_is_included(self):
        project_id = "2026-11-29_publicacion-existente"
        self.main_plan_content = """# Plan
| Día | YouTube | TikTok | Facebook |
| Dom 29 | 07:00 Otra cápsula | 07:00 Otra cápsula | 07:00 Otra cápsula |
"""
        self.main_files = {
            "data/publicaciones.json": [{
                "fecha": "2026-11-29",
                "project_id": project_id,
                "slot": "17:00",
                "yt_id": "video123",
                "titulo": "Publicación existente",
                "origen": "desconocido",
            }]
        }
        calendar = registro_editorial.calendario_principal("2026-11-29")
        record = next(row for row in calendar["ocupaciones"] if row["project_id"] == project_id)
        self.assertEqual(record["_source"], "publicacion")
        self.assertEqual(record["video_id"], "video123")
        self.assertEqual(record["slot_local"], "17:00")


    def test_rotation_and_style_selectors_merge_main_history_read_only(self):
        local_rotation = [{
            "fecha": "2026-11-18",
            "project_id": "2026-11-18_overlap",
            "tema": "Copia local antigua",
            "estilo": "estilo_local",
            "estructura": "estructura_local",
        }]
        local_publications = []
        local_styles = [{"estilo": "estilo_local", "proyecto": "2026-11-17_local_style"}]
        rotation_path = registro_editorial.ROOT / "data" / "rotacion.json"
        publications_path = registro_editorial.ROOT / "data" / "publicaciones.json"
        styles_path = registro_editorial.ROOT / "data" / "estilos_usados.json"
        self.write_json(rotation_path, local_rotation)
        self.write_json(publications_path, local_publications)
        self.write_json(styles_path, local_styles)
        self.main_files = {
            "data/rotacion.json": [
                {
                    "fecha": "2026-11-18",
                    "project_id": "2026-11-18_overlap",
                    "tema": "Registro de main",
                    "estilo": "neon_noir",
                    "estructura": "comparacion",
                    "cama": "pizzicato",
                },
                {
                    "fecha": "2026-11-21",
                    "project_id": "2026-11-21_main_rotation",
                    "tema": "Rotación de main",
                    "estilo": "papel_rasgado_capas",
                    "estructura": "historia",
                    "cama": "marimba",
                },
            ],
            "data/publicaciones.json": [
                {
                    "fecha": "2026-11-23",
                    "project_id": "2026-11-23_main_publication",
                    "title": "Publicación de main",
                    "estilo": "risografia",
                    "estructura": "pregunta",
                    "cama": "pulso",
                },
            ],
            "data/estilos_usados.json": [
                {
                    "estilo": "dibujo_cientifico_scratchboard",
                    "proyecto": "2026-11-10_main_style_only",
                },
            ],
        }

        records = registro_editorial.registros()
        status = registro_editorial.estado_historial_principal()
        self.assertEqual(status["estado"], "CARGADO")
        self.assertEqual(len(status["fuentes"]), 2)
        by_id = {row["project_id"]: row for row in records if row.get("project_id")}
        self.assertEqual(by_id["2026-11-18_overlap"]["estilo"], "neon_noir")
        self.assertEqual(by_id["2026-11-18_overlap"]["estructura"], "comparacion")
        self.assertIn("2026-11-21_main_rotation", by_id)
        self.assertIn("2026-11-23_main_publication", by_id)
        self.assertNotIn("2026-11-10_main_style_only", by_id)
        main_styles, styles_status = registro_editorial.estilos_usados_principal()
        self.assertEqual(styles_status["estado"], "CARGADO")
        self.assertEqual(len(main_styles), 1)
        self.assertEqual(
            sum(1 for row in records if row.get("project_id") == "2026-11-18_overlap"),
            1,
        )

        import rotacion
        import rotar_estilo
        self.assertIn(
            "2026-11-21_main_rotation",
            {row.get("project_id") for row in rotacion.historial()},
        )
        with mock.patch.object(rotar_estilo, "LOG", str(styles_path)):
            used = rotar_estilo.usados()
        used_by_project = {row["proyecto"]: row["estilo"] for row in used}
        self.assertEqual(
            used_by_project["2026-11-10_main_style_only"],
            "dibujo_cientifico_scratchboard",
        )
        self.assertEqual(used_by_project["2026-11-21_main_rotation"], "papel_rasgado_capas")
        self.assertEqual(used_by_project["2026-11-23_main_publication"], "risografia")

        self.assertEqual(json.loads(rotation_path.read_text(encoding="utf-8")), local_rotation)
        self.assertEqual(json.loads(publications_path.read_text(encoding="utf-8")), local_publications)
        self.assertEqual(json.loads(styles_path.read_text(encoding="utf-8")), local_styles)

    def test_rotation_and_style_selectors_fail_closed_without_main_history(self):
        self.main_fetch_mock.side_effect = lambda path: (None, None, "URLError: DNS unavailable")
        status = registro_editorial.estado_historial_principal()
        self.assertEqual(status["estado"], "NO_CONSULTADO")
        registro_editorial.registros()
        status = registro_editorial.estado_historial_principal()
        self.assertEqual(status["estado"], "INCOMPLETO")
        self.assertEqual(len(status["errores"]), 2)

        import rotacion
        import rotar_estilo
        with self.assertRaisesRegex(RuntimeError, "Historial editorial principal incompleto"):
            rotacion.historial()
        with mock.patch.object(rotar_estilo, "LOG", str(registro_editorial.ROOT / "data" / "estilos_usados.json")):
            with self.assertRaisesRegex(RuntimeError, "Historial editorial principal incompleto"):
                rotar_estilo.usados()


    def test_style_selector_fails_closed_without_main_style_log(self):
        def main_file(path):
            if path in {"data/rotacion.json", "data/publicaciones.json"}:
                return "[]", f"test-{path}", None
            return None, None, "URLError: DNS unavailable"

        self.main_fetch_mock.side_effect = main_file
        import rotar_estilo
        with mock.patch.object(rotar_estilo, "LOG", str(registro_editorial.ROOT / "data" / "estilos_usados.json")):
            with self.assertRaisesRegex(RuntimeError, "Historial de estilos principal incompleto"):
                rotar_estilo.usados()


if __name__ == "__main__":
    unittest.main()
