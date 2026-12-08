"""مولّد تلقائياً — مكتبة dbt_orchestra لـ APL.

مكتبة orchestra_dbt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية orchestra_dbt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DBT_ORCHESTRA_FUNCS = {
    "ورتشيسترا_دبت_إعداد_جلب_ورتشيسترا_ابي_مفتاح": "orchestra_dbt.config.get_orchestra_api_key",
    "ورتشيسترا_دبت_إعداد_جلب_ورتشيسترا_حالة_ملف_ينف_وفيريد": "orchestra_dbt.config.get_orchestra_state_file_env_override",
    "ورتشيسترا_دبت_إعداد_حمّل_ورتشيسترا_دبت_سيتينجس": "orchestra_dbt.config.load_orchestra_dbt_settings",
    "ورتشيسترا_دبت_إعداد_ورتشيسترا_دبت_سيتينجس": "orchestra_dbt.config.OrchestraDbtSettings",
    "ورتشيسترا_دبت_اسيت_يكستيرنال_يد_جينيرات_اسيت_يكستيرنال_يد": "orchestra_dbt.asset_external_id.generate_asset_external_id",
    "ورتشيسترا_دبت_باتشير_باتش_سقل_فيليس": "orchestra_dbt.patcher.patch_sql_files",
    "ورتشيسترا_دبت_باتشير_باتش_سيد_بروبيرتيس": "orchestra_dbt.patcher.patch_seed_properties",
    "ورتشيسترا_دبت_باتشير_باتش_ملف": "orchestra_dbt.patcher.patch_file",
    "ورتشيسترا_دبت_باتشير_ريفيرت_باتش_ملف": "orchestra_dbt.patcher.revert_patch_file",
    "ورتشيسترا_دبت_باتشير_ريفيرت_باتشينج": "orchestra_dbt.patcher.revert_patching",
    "ورتشيسترا_دبت_بروجيكت_ديسكوفيري_جد_ورتشيسترا_دبت_إعداد": "orchestra_dbt.project_discovery.find_orchestra_dbt_config",
    "ورتشيسترا_دبت_بويلد_بعد_بارس_بويلد_بعد_دوراتيون_دقائق": "orchestra_dbt.build_after.parse_build_after_duration_minutes",
    "ورتشيسترا_دبت_بويلد_بعد_بارس_فريشنيس_إعداد": "orchestra_dbt.build_after.parse_freshness_config",
    "ورتشيسترا_دبت_بويلد_بعد_بروباجات_فريشنيس_إعداد": "orchestra_dbt.build_after.propagate_freshness_config",
    "ورتشيسترا_دبت_تارجيت_فيندير_جد_باكاجيس_ينستال_مسار": "orchestra_dbt.target_finder.find_packages_install_path",
    "ورتشيسترا_دبت_تارجيت_فيندير_جد_بروجيكت_دير": "orchestra_dbt.target_finder.find_project_dir",
    "ورتشيسترا_دبت_تارجيت_فيندير_جد_تارجيت_دير": "orchestra_dbt.target_finder.find_target_dir",
    "ورتشيسترا_دبت_تارجيت_فيندير_جد_تارجيت_ين_ارجس": "orchestra_dbt.target_finder.find_target_in_args",
    "ورتشيسترا_دبت_تارجيت_فيندير_جد_علم_قيمة": "orchestra_dbt.target_finder.find_flag_value",
    "ورتشيسترا_دبت_تشيكسوم_كالكولات_تشيكسوم": "orchestra_dbt.checksum.calculate_checksum",
    "ورتشيسترا_دبت_حالة_أنواع_بارس_ابفس_وري": "orchestra_dbt.state_types.parse_abfs_uri",
    "ورتشيسترا_دبت_حالة_أنواع_بارس_جكس_وري": "orchestra_dbt.state_types.parse_gcs_uri",
    "ورتشيسترا_دبت_حالة_أنواع_بارس_س_3_وري": "orchestra_dbt.state_types.parse_s3_uri",
    "ورتشيسترا_دبت_حالة_أنواع_باكيند_إعداد_فروم_حالة_لوكاتيون": "orchestra_dbt.state_types.backend_config_from_state_location",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_إعداد": "orchestra_dbt.state_types.StateBackendConfig",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند": "orchestra_dbt.state_types.StateBackendKind",
    "ورتشيسترا_دبت_حالة_باكيندس_أساس_حالة_باكيند": "orchestra_dbt.state_backends.base.StateBackend",
    "ورتشيسترا_دبت_حالة_باكيندس_أساس_حالة_باكيند_حمّل": "orchestra_dbt.state_backends.base.StateBackend.load",
    "ورتشيسترا_دبت_حالة_باكيندس_أساس_حالة_باكيند_ساف": "orchestra_dbt.state_backends.base.StateBackend.save",
    "ورتشيسترا_دبت_حالة_باكيندس_ازور_ازور_حالة_باكيند": "orchestra_dbt.state_backends.azure.AzureStateBackend",
    "ورتشيسترا_دبت_حالة_باكيندس_ازور_ازور_حالة_باكيند_حمّل": "orchestra_dbt.state_backends.azure.AzureStateBackend.load",
    "ورتشيسترا_دبت_حالة_باكيندس_ازور_ازور_حالة_باكيند_ساف": "orchestra_dbt.state_backends.azure.AzureStateBackend.save",
    "ورتشيسترا_دبت_حالة_باكيندس_تسجيل_سجل_حالة_سافيد": "orchestra_dbt.state_backends.logging.log_state_saved",
    "ورتشيسترا_دبت_حالة_باكيندس_تسجيل_سجل_حالة_لوديد": "orchestra_dbt.state_backends.logging.log_state_loaded",
    "ورتشيسترا_دبت_حالة_باكيندس_جكس_GCS_حالة_باكيند": "orchestra_dbt.state_backends.gcs.GCSStateBackend",
    "ورتشيسترا_دبت_حالة_باكيندس_جكس_GCS_حالة_باكيند_حمّل": "orchestra_dbt.state_backends.gcs.GCSStateBackend.load",
    "ورتشيسترا_دبت_حالة_باكيندس_جكس_GCS_حالة_باكيند_ساف": "orchestra_dbt.state_backends.gcs.GCSStateBackend.save",
    "ورتشيسترا_دبت_حالة_باكيندس_فاكتوري_ريسولف_حالة_باكيند_إعداد": "orchestra_dbt.state_backends.factory.resolve_state_backend_config",
    "ورتشيسترا_دبت_حالة_باكيندس_فاكتوري_ريسولفيد_حالة_باكيند": "orchestra_dbt.state_backends.factory.resolved_state_backend",
    "ورتشيسترا_دبت_حالة_باكيندس_لوكال_ملف_لوكال_ملف_حالة_باكيند": "orchestra_dbt.state_backends.local_file.LocalFileStateBackend",
    "ورتشيسترا_دبت_حالة_باكيندس_لوكال_ملف_لوكال_ملف_حالة_باكيند_حمّل": "orchestra_dbt.state_backends.local_file.LocalFileStateBackend.load",
    "ورتشيسترا_دبت_حالة_باكيندس_لوكال_ملف_لوكال_ملف_حالة_باكيند_ساف": "orchestra_dbt.state_backends.local_file.LocalFileStateBackend.save",
    "ورتشيسترا_دبت_حالة_باكيندس_هتب_هتب_حالة_باكيند": "orchestra_dbt.state_backends.http.HttpStateBackend",
    "ورتشيسترا_دبت_حالة_باكيندس_هتب_هتب_حالة_باكيند_حمّل": "orchestra_dbt.state_backends.http.HttpStateBackend.load",
    "ورتشيسترا_دبت_حالة_باكيندس_هتب_هتب_حالة_باكيند_ساف": "orchestra_dbt.state_backends.http.HttpStateBackend.save",
    "ورتشيسترا_دبت_حالة_جلب_آخر_وبداتيد_فروم_شغّل_ريسولتس": "orchestra_dbt.state.get_last_updated_from_run_results",
    "ورتشيسترا_دبت_حالة_حدّث_حالة": "orchestra_dbt.state.update_state",
    "ورتشيسترا_دبت_حالة_حمّل_حالة": "orchestra_dbt.state.load_state",
    "ورتشيسترا_دبت_حالة_ساف_حالة": "orchestra_dbt.state.save_state",
    "ورتشيسترا_دبت_حالة_فيلتيرس_ابلي_ينتيجراتيون_اكاونت_صفّي": "orchestra_dbt.state_filters.apply_integration_account_filter",
    "ورتشيسترا_دبت_حالة_يرورس_حالة_حمّل_خطأ": "orchestra_dbt.state_errors.StateLoadError",
    "ورتشيسترا_دبت_حالة_يرورس_حالة_ساف_خطأ": "orchestra_dbt.state_errors.StateSaveError",
    "ورتشيسترا_دبت_داج_كالكولات_فريشنيس_عند_نود": "orchestra_dbt.dag.calculate_freshness_on_node",
    "ورتشيسترا_دبت_داج_كونستروكت_داج": "orchestra_dbt.dag.construct_dag",
    "ورتشيسترا_دبت_ريلاتيون_يكسيستينك_ابلي_ريلاتيون_يكسيستينك_جات": "orchestra_dbt.relation_existence.apply_relation_existence_gate",
    "ورتشيسترا_دبت_ريلاتيون_يكسيستينك_جد_عرض_ساورسيس": "orchestra_dbt.relation_existence.find_view_sources",
    "ورتشيسترا_دبت_ريلاتيون_يكسيستينك_جد_ميسينج_ريلاتيونس": "orchestra_dbt.relation_existence.find_missing_relations",
    "ورتشيسترا_دبت_ريلاتيون_يكسيستينك_كوليكت_ريوس_كانديداتيس": "orchestra_dbt.relation_existence.collect_reuse_candidates",
    "ورتشيسترا_دبت_ساو_بويلد_ديبيندينسي_جرافس": "orchestra_dbt.sao.build_dependency_graphs",
    "ورتشيسترا_دبت_ساو_شاولد_مارك_ديرتي_فروم_سينجل_وبستريم": "orchestra_dbt.sao.should_mark_dirty_from_single_upstream",
    "ورتشيسترا_دبت_ساو_كالكولات_نوديس_إلى_شغّل": "orchestra_dbt.sao.calculate_nodes_to_run",
    "ورتشيسترا_دبت_ساورك_فريشنيس_جلب_ارجس_فور_ساورك_فريشنيس": "orchestra_dbt.source_freshness.get_args_for_source_freshness",
    "ورتشيسترا_دبت_ساورك_فريشنيس_جلب_ساورك_فريشنيس": "orchestra_dbt.source_freshness.get_source_freshness",
    "ورتشيسترا_دبت_ساورك_فريشنيس_شاولد_استثناء_ساورك": "orchestra_dbt.source_freshness.should_exclude_source",
    "ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_داتابريكس_تري_داتابريكس_فالباك": "orchestra_dbt.source_freshness.fallbacks.databricks.try_databricks_fallback",
    "ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_ريجيستري_تري_ريجيستيريد_فالباك": "orchestra_dbt.source_freshness.fallbacks.registry.try_registered_fallback",
    "ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_ريجيستري_لوديد_عند_فيلدس_ونسيت": "orchestra_dbt.source_freshness.fallbacks.registry.loaded_at_fields_unset",
    "ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_كومون_بارس_كويري_تيميستامب_سيل": "orchestra_dbt.source_freshness.fallbacks.common.parse_query_timestamp_cell",
    "ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_كومون_بويلد_ساورك_فريشنيس_نتيجة_فروم_لوديد_عند": "orchestra_dbt.source_freshness.fallbacks.common.build_source_freshness_result_from_loaded_at",
    "ورتشيسترا_دبت_فول_ريفريش_فيندير_هل_فول_ريفريش_ريكويستيد": "orchestra_dbt.full_refresh_finder.is_full_refresh_requested",
    "ورتشيسترا_دبت_كومباتيبيليتي_دبت_كور_يمبورت_خطأ_ميساج": "orchestra_dbt.compatibility.dbt_core_import_error_message",
    "ورتشيسترا_دبت_كومباتيبيليتي_ريليس_كونيكتيونس": "orchestra_dbt.compatibility.release_connections",
    "ورتشيسترا_دبت_كومباتيبيليتي_هل_دبت_ف_2": "orchestra_dbt.compatibility.is_dbt_v2",
    "ورتشيسترا_دبت_لس_جلب_ارجس_فور_لس": "orchestra_dbt.ls.get_args_for_ls",
    "ورتشيسترا_دبت_لس_جلب_نوديس_إلى_شغّل": "orchestra_dbt.ls.get_nodes_to_run",
    "ورتشيسترا_دبت_لس_نوديس_إلى_شغّل": "orchestra_dbt.ls.NodesToRun",
    "ورتشيسترا_دبت_لوجير_سجل_خطأ": "orchestra_dbt.logger.log_error",
    "ورتشيسترا_دبت_لوجير_سجل_ديبوج": "orchestra_dbt.logger.log_debug",
    "ورتشيسترا_دبت_لوجير_سجل_ريوسيد_نوديس": "orchestra_dbt.logger.log_reused_nodes",
    "ورتشيسترا_دبت_لوجير_سجل_معلومات": "orchestra_dbt.logger.log_info",
    "ورتشيسترا_دبت_لوجير_سجل_وارن": "orchestra_dbt.logger.log_warn",
    "ورتشيسترا_دبت_موديفي_حدّث_سيليكتورس_يامل": "orchestra_dbt.modify.update_selectors_yaml",
    "ورتشيسترا_دبت_موديفي_ريستور_ملف": "orchestra_dbt.modify.restore_file",
    "ورتشيسترا_دبت_موديفي_سنابشوت_ملف": "orchestra_dbt.modify.snapshot_file",
    "ورتشيسترا_دبت_موديفي_موديفي_دبت_كوماند": "orchestra_dbt.modify.modify_dbt_command",
    "ورتشيسترا_دبت_موديلس_بارسيد_داج": "orchestra_dbt.models.ParsedDag",
    "ورتشيسترا_دبت_موديلس_حالة_ابي_موديل": "orchestra_dbt.models.StateApiModel",
    "ورتشيسترا_دبت_موديلس_حالة_عنصر": "orchestra_dbt.models.StateItem",
    "ورتشيسترا_دبت_موديلس_ساورك_فريشنيس": "orchestra_dbt.models.SourceFreshness",
    "ورتشيسترا_دبت_موديلس_ساورك_نود": "orchestra_dbt.models.SourceNode",
    "ورتشيسترا_دبت_موديلس_فريشنيس": "orchestra_dbt.models.Freshness",
    "ورتشيسترا_دبت_موديلس_فريشنيس_إعداد": "orchestra_dbt.models.FreshnessConfig",
    "ورتشيسترا_دبت_موديلس_ماتيرياليساتيون_نود": "orchestra_dbt.models.MaterialisationNode",
    "ورتشيسترا_دبت_موديلس_نود": "orchestra_dbt.models.Node",
    "ورتشيسترا_دبت_موديلس_نود_نوع": "orchestra_dbt.models.NodeType",
    "ورتشيسترا_دبت_موديلس_يدج": "orchestra_dbt.models.Edge",
    "ورتشيسترا_دبت_وتيلس_حمّل_جسون": "orchestra_dbt.utils.load_json",
    "ورتشيسترا_دبت_وتيلس_حمّل_سيد_بايتات": "orchestra_dbt.utils.load_seed_bytes",
    "ورتشيسترا_دبت_وتيلس_حمّل_يامل": "orchestra_dbt.utils.load_yaml",
    "ورتشيسترا_دبت_وتيلس_ساف_يامل": "orchestra_dbt.utils.save_yaml",
    "ورتشيسترا_دبت_ورتشيسترا_هل_وارن": "orchestra_dbt.orchestra.is_warn",
}

DBT_ORCHESTRA_CONSTS = {
    "ورتشيسترا_دبت_باتشير_ورتشيسترا_ريوسيد_NODE": "orchestra_dbt.patcher.ORCHESTRA_REUSED_NODE",
    "ورتشيسترا_دبت_تشيكسوم_MAX_SEED_SIZE_BYTES": "orchestra_dbt.checksum.MAX_SEED_SIZE_BYTES",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_AZURE": "orchestra_dbt.state_types.StateBackendKind.AZURE",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_GCS": "orchestra_dbt.state_types.StateBackendKind.GCS",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_HTTP": "orchestra_dbt.state_types.StateBackendKind.HTTP",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_LOCAL_FILE": "orchestra_dbt.state_types.StateBackendKind.LOCAL_FILE",
    "ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_S3": "orchestra_dbt.state_types.StateBackendKind.S3",
    "ورتشيسترا_دبت_كلي_سيرفيك_NAME": "orchestra_dbt.cli.SERVICE_NAME",
    "ورتشيسترا_دبت_كومباتيبيليتي_سوبورتيد_DBT_CORE_SPEC": "orchestra_dbt.compatibility.SUPPORTED_DBT_CORE_SPEC",
    "ورتشيسترا_دبت_كونستانتس_MAX_SEED_SIZE_BYTES": "orchestra_dbt.constants.MAX_SEED_SIZE_BYTES",
    "ورتشيسترا_دبت_كونستانتس_سوبورتيد_DBT_CORE_SPEC": "orchestra_dbt.constants.SUPPORTED_DBT_CORE_SPEC",
    "ورتشيسترا_دبت_كونستانتس_سيرفيك_NAME": "orchestra_dbt.constants.SERVICE_NAME",
    "ورتشيسترا_دبت_كونستانتس_ورتشيسترا_ريوسيد_NODE": "orchestra_dbt.constants.ORCHESTRA_REUSED_NODE",
    "ورتشيسترا_دبت_كونستانتس_ينديريكت_سيليكتيون_كاوتياوس": "orchestra_dbt.constants.INDIRECT_SELECTION_CAUTIOUS",
    "ورتشيسترا_دبت_لوجير_سيرفيك_NAME": "orchestra_dbt.logger.SERVICE_NAME",
    "ورتشيسترا_دبت_موديفي_ورتشيسترا_ريوسيد_NODE": "orchestra_dbt.modify.ORCHESTRA_REUSED_NODE",
    "ورتشيسترا_دبت_موديفي_ينديريكت_سيليكتيون_كاوتياوس": "orchestra_dbt.modify.INDIRECT_SELECTION_CAUTIOUS",
    "ورتشيسترا_دبت_موديلس_فريشنيس_CLEAN": "orchestra_dbt.models.Freshness.CLEAN",
    "ورتشيسترا_دبت_موديلس_فريشنيس_DIRTY": "orchestra_dbt.models.Freshness.DIRTY",
    "ورتشيسترا_دبت_موديلس_نود_نوع_ساورك": "orchestra_dbt.models.NodeType.SOURCE",
    "ورتشيسترا_دبت_موديلس_نود_نوع_ماتيرياليساتيون": "orchestra_dbt.models.NodeType.MATERIALISATION",
}

IMPORT_MODULES = ['orchestra_dbt', 'orchestra_dbt.asset_external_id', 'orchestra_dbt.build_after', 'orchestra_dbt.checksum', 'orchestra_dbt.cli', 'orchestra_dbt.compatibility', 'orchestra_dbt.config', 'orchestra_dbt.constants', 'orchestra_dbt.dag', 'orchestra_dbt.full_refresh_finder', 'orchestra_dbt.logger', 'orchestra_dbt.ls', 'orchestra_dbt.models', 'orchestra_dbt.modify', 'orchestra_dbt.orchestra', 'orchestra_dbt.patcher', 'orchestra_dbt.project_discovery', 'orchestra_dbt.relation_existence', 'orchestra_dbt.sao', 'orchestra_dbt.source_freshness', 'orchestra_dbt.source_freshness.fallbacks.common', 'orchestra_dbt.source_freshness.fallbacks.databricks', 'orchestra_dbt.source_freshness.fallbacks.registry', 'orchestra_dbt.state', 'orchestra_dbt.state_backends.azure', 'orchestra_dbt.state_backends.base', 'orchestra_dbt.state_backends.factory', 'orchestra_dbt.state_backends.gcs', 'orchestra_dbt.state_backends.http', 'orchestra_dbt.state_backends.local_file', 'orchestra_dbt.state_backends.logging', 'orchestra_dbt.state_errors', 'orchestra_dbt.state_filters', 'orchestra_dbt.state_types', 'orchestra_dbt.target_finder', 'orchestra_dbt.utils']
IMPORT_CHECK = r"(?<![\w.])(?:orchestra_dbt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DBT_ORCHESTRA_HELP = [
    "# dbt_orchestra - مكتبة orchestra_dbt للغة APL",
]

_DBT_ORCHESTRA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dbt_orchestra_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DBT_ORCHESTRA_CONSTS:
        return DBT_ORCHESTRA_CONSTS[word]
    if word in DBT_ORCHESTRA_FUNCS:
        return DBT_ORCHESTRA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DBT_ORCHESTRA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DBT_ORCHESTRA_TOKEN.sub(_dbt_orchestra_replace, text)
