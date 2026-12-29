Last updated: 2026-12-08

# مكتبة dbt_orchestra للغة APL

مكتبة orchestra_dbt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `orchestra_dbt`.

## التثبيت

```
عمار مكتبة تحميل dbt_orchestra
```

أو من داخل مشروعك:

```apl
استورد orchestra_dbt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `orchestra_dbt`، فلازم تكون متسطبة:

```
pip install dbt-orchestra
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 101، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ورتشيسترا_دبت_إعداد_جلب_ورتشيسترا_ابي_مفتاح` | `orchestra_dbt.config.get_orchestra_api_key` | دالة |
| `ورتشيسترا_دبت_إعداد_جلب_ورتشيسترا_حالة_ملف_ينف_وفيريد` | `orchestra_dbt.config.get_orchestra_state_file_env_override` | دالة |
| `ورتشيسترا_دبت_إعداد_حمّل_ورتشيسترا_دبت_سيتينجس` | `orchestra_dbt.config.load_orchestra_dbt_settings` | دالة |
| `ورتشيسترا_دبت_إعداد_ورتشيسترا_دبت_سيتينجس` | `orchestra_dbt.config.OrchestraDbtSettings` | دالة |
| `ورتشيسترا_دبت_اسيت_يكستيرنال_يد_جينيرات_اسيت_يكستيرنال_يد` | `orchestra_dbt.asset_external_id.generate_asset_external_id` | دالة |
| `ورتشيسترا_دبت_باتشير_باتش_سقل_فيليس` | `orchestra_dbt.patcher.patch_sql_files` | دالة |
| `ورتشيسترا_دبت_باتشير_باتش_سيد_بروبيرتيس` | `orchestra_dbt.patcher.patch_seed_properties` | دالة |
| `ورتشيسترا_دبت_باتشير_باتش_ملف` | `orchestra_dbt.patcher.patch_file` | دالة |
| `ورتشيسترا_دبت_باتشير_ريفيرت_باتش_ملف` | `orchestra_dbt.patcher.revert_patch_file` | دالة |
| `ورتشيسترا_دبت_باتشير_ريفيرت_باتشينج` | `orchestra_dbt.patcher.revert_patching` | دالة |
| `ورتشيسترا_دبت_بروجيكت_ديسكوفيري_جد_ورتشيسترا_دبت_إعداد` | `orchestra_dbt.project_discovery.find_orchestra_dbt_config` | دالة |
| `ورتشيسترا_دبت_بويلد_بعد_بارس_بويلد_بعد_دوراتيون_دقائق` | `orchestra_dbt.build_after.parse_build_after_duration_minutes` | دالة |
| `ورتشيسترا_دبت_بويلد_بعد_بارس_فريشنيس_إعداد` | `orchestra_dbt.build_after.parse_freshness_config` | دالة |
| `ورتشيسترا_دبت_بويلد_بعد_بروباجات_فريشنيس_إعداد` | `orchestra_dbt.build_after.propagate_freshness_config` | دالة |
| `ورتشيسترا_دبت_تارجيت_فيندير_جد_باكاجيس_ينستال_مسار` | `orchestra_dbt.target_finder.find_packages_install_path` | دالة |
| `ورتشيسترا_دبت_تارجيت_فيندير_جد_بروجيكت_دير` | `orchestra_dbt.target_finder.find_project_dir` | دالة |
| `ورتشيسترا_دبت_تارجيت_فيندير_جد_تارجيت_دير` | `orchestra_dbt.target_finder.find_target_dir` | دالة |
| `ورتشيسترا_دبت_تارجيت_فيندير_جد_تارجيت_ين_ارجس` | `orchestra_dbt.target_finder.find_target_in_args` | دالة |
| `ورتشيسترا_دبت_تارجيت_فيندير_جد_علم_قيمة` | `orchestra_dbt.target_finder.find_flag_value` | دالة |
| `ورتشيسترا_دبت_تشيكسوم_كالكولات_تشيكسوم` | `orchestra_dbt.checksum.calculate_checksum` | دالة |
| `ورتشيسترا_دبت_حالة_أنواع_بارس_ابفس_وري` | `orchestra_dbt.state_types.parse_abfs_uri` | دالة |
| `ورتشيسترا_دبت_حالة_أنواع_بارس_جكس_وري` | `orchestra_dbt.state_types.parse_gcs_uri` | دالة |
| `ورتشيسترا_دبت_حالة_أنواع_بارس_س_3_وري` | `orchestra_dbt.state_types.parse_s3_uri` | دالة |
| `ورتشيسترا_دبت_حالة_أنواع_باكيند_إعداد_فروم_حالة_لوكاتيون` | `orchestra_dbt.state_types.backend_config_from_state_location` | دالة |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_إعداد` | `orchestra_dbt.state_types.StateBackendConfig` | دالة |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند` | `orchestra_dbt.state_types.StateBackendKind` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_أساس_حالة_باكيند` | `orchestra_dbt.state_backends.base.StateBackend` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_أساس_حالة_باكيند_حمّل` | `orchestra_dbt.state_backends.base.StateBackend.load` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_أساس_حالة_باكيند_ساف` | `orchestra_dbt.state_backends.base.StateBackend.save` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_ازور_ازور_حالة_باكيند` | `orchestra_dbt.state_backends.azure.AzureStateBackend` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_ازور_ازور_حالة_باكيند_حمّل` | `orchestra_dbt.state_backends.azure.AzureStateBackend.load` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_ازور_ازور_حالة_باكيند_ساف` | `orchestra_dbt.state_backends.azure.AzureStateBackend.save` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_تسجيل_سجل_حالة_سافيد` | `orchestra_dbt.state_backends.logging.log_state_saved` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_تسجيل_سجل_حالة_لوديد` | `orchestra_dbt.state_backends.logging.log_state_loaded` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_جكس_GCS_حالة_باكيند` | `orchestra_dbt.state_backends.gcs.GCSStateBackend` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_جكس_GCS_حالة_باكيند_حمّل` | `orchestra_dbt.state_backends.gcs.GCSStateBackend.load` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_جكس_GCS_حالة_باكيند_ساف` | `orchestra_dbt.state_backends.gcs.GCSStateBackend.save` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_فاكتوري_ريسولف_حالة_باكيند_إعداد` | `orchestra_dbt.state_backends.factory.resolve_state_backend_config` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_فاكتوري_ريسولفيد_حالة_باكيند` | `orchestra_dbt.state_backends.factory.resolved_state_backend` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_لوكال_ملف_لوكال_ملف_حالة_باكيند` | `orchestra_dbt.state_backends.local_file.LocalFileStateBackend` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_لوكال_ملف_لوكال_ملف_حالة_باكيند_حمّل` | `orchestra_dbt.state_backends.local_file.LocalFileStateBackend.load` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_لوكال_ملف_لوكال_ملف_حالة_باكيند_ساف` | `orchestra_dbt.state_backends.local_file.LocalFileStateBackend.save` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_هتب_هتب_حالة_باكيند` | `orchestra_dbt.state_backends.http.HttpStateBackend` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_هتب_هتب_حالة_باكيند_حمّل` | `orchestra_dbt.state_backends.http.HttpStateBackend.load` | دالة |
| `ورتشيسترا_دبت_حالة_باكيندس_هتب_هتب_حالة_باكيند_ساف` | `orchestra_dbt.state_backends.http.HttpStateBackend.save` | دالة |
| `ورتشيسترا_دبت_حالة_جلب_آخر_وبداتيد_فروم_شغّل_ريسولتس` | `orchestra_dbt.state.get_last_updated_from_run_results` | دالة |
| `ورتشيسترا_دبت_حالة_حدّث_حالة` | `orchestra_dbt.state.update_state` | دالة |
| `ورتشيسترا_دبت_حالة_حمّل_حالة` | `orchestra_dbt.state.load_state` | دالة |
| `ورتشيسترا_دبت_حالة_ساف_حالة` | `orchestra_dbt.state.save_state` | دالة |
| `ورتشيسترا_دبت_حالة_فيلتيرس_ابلي_ينتيجراتيون_اكاونت_صفّي` | `orchestra_dbt.state_filters.apply_integration_account_filter` | دالة |
| `ورتشيسترا_دبت_حالة_يرورس_حالة_حمّل_خطأ` | `orchestra_dbt.state_errors.StateLoadError` | دالة |
| `ورتشيسترا_دبت_حالة_يرورس_حالة_ساف_خطأ` | `orchestra_dbt.state_errors.StateSaveError` | دالة |
| `ورتشيسترا_دبت_داج_كالكولات_فريشنيس_عند_نود` | `orchestra_dbt.dag.calculate_freshness_on_node` | دالة |
| `ورتشيسترا_دبت_داج_كونستروكت_داج` | `orchestra_dbt.dag.construct_dag` | دالة |
| `ورتشيسترا_دبت_ريلاتيون_يكسيستينك_ابلي_ريلاتيون_يكسيستينك_جات` | `orchestra_dbt.relation_existence.apply_relation_existence_gate` | دالة |
| `ورتشيسترا_دبت_ريلاتيون_يكسيستينك_جد_عرض_ساورسيس` | `orchestra_dbt.relation_existence.find_view_sources` | دالة |
| `ورتشيسترا_دبت_ريلاتيون_يكسيستينك_جد_ميسينج_ريلاتيونس` | `orchestra_dbt.relation_existence.find_missing_relations` | دالة |
| `ورتشيسترا_دبت_ريلاتيون_يكسيستينك_كوليكت_ريوس_كانديداتيس` | `orchestra_dbt.relation_existence.collect_reuse_candidates` | دالة |
| `ورتشيسترا_دبت_ساو_بويلد_ديبيندينسي_جرافس` | `orchestra_dbt.sao.build_dependency_graphs` | دالة |
| `ورتشيسترا_دبت_ساو_شاولد_مارك_ديرتي_فروم_سينجل_وبستريم` | `orchestra_dbt.sao.should_mark_dirty_from_single_upstream` | دالة |
| `ورتشيسترا_دبت_ساو_كالكولات_نوديس_إلى_شغّل` | `orchestra_dbt.sao.calculate_nodes_to_run` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_جلب_ارجس_فور_ساورك_فريشنيس` | `orchestra_dbt.source_freshness.get_args_for_source_freshness` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_جلب_ساورك_فريشنيس` | `orchestra_dbt.source_freshness.get_source_freshness` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_شاولد_استثناء_ساورك` | `orchestra_dbt.source_freshness.should_exclude_source` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_داتابريكس_تري_داتابريكس_فالباك` | `orchestra_dbt.source_freshness.fallbacks.databricks.try_databricks_fallback` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_ريجيستري_تري_ريجيستيريد_فالباك` | `orchestra_dbt.source_freshness.fallbacks.registry.try_registered_fallback` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_ريجيستري_لوديد_عند_فيلدس_ونسيت` | `orchestra_dbt.source_freshness.fallbacks.registry.loaded_at_fields_unset` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_كومون_بارس_كويري_تيميستامب_سيل` | `orchestra_dbt.source_freshness.fallbacks.common.parse_query_timestamp_cell` | دالة |
| `ورتشيسترا_دبت_ساورك_فريشنيس_فالباكس_كومون_بويلد_ساورك_فريشنيس_نتيجة_فروم_لوديد_عند` | `orchestra_dbt.source_freshness.fallbacks.common.build_source_freshness_result_from_loaded_at` | دالة |
| `ورتشيسترا_دبت_فول_ريفريش_فيندير_هل_فول_ريفريش_ريكويستيد` | `orchestra_dbt.full_refresh_finder.is_full_refresh_requested` | دالة |
| `ورتشيسترا_دبت_كومباتيبيليتي_دبت_كور_يمبورت_خطأ_ميساج` | `orchestra_dbt.compatibility.dbt_core_import_error_message` | دالة |
| `ورتشيسترا_دبت_كومباتيبيليتي_ريليس_كونيكتيونس` | `orchestra_dbt.compatibility.release_connections` | دالة |
| `ورتشيسترا_دبت_كومباتيبيليتي_هل_دبت_ف_2` | `orchestra_dbt.compatibility.is_dbt_v2` | دالة |
| `ورتشيسترا_دبت_لس_جلب_ارجس_فور_لس` | `orchestra_dbt.ls.get_args_for_ls` | دالة |
| `ورتشيسترا_دبت_لس_جلب_نوديس_إلى_شغّل` | `orchestra_dbt.ls.get_nodes_to_run` | دالة |
| `ورتشيسترا_دبت_لس_نوديس_إلى_شغّل` | `orchestra_dbt.ls.NodesToRun` | دالة |
| `ورتشيسترا_دبت_لوجير_سجل_خطأ` | `orchestra_dbt.logger.log_error` | دالة |
| `ورتشيسترا_دبت_لوجير_سجل_ديبوج` | `orchestra_dbt.logger.log_debug` | دالة |
| `ورتشيسترا_دبت_لوجير_سجل_ريوسيد_نوديس` | `orchestra_dbt.logger.log_reused_nodes` | دالة |
| `ورتشيسترا_دبت_لوجير_سجل_معلومات` | `orchestra_dbt.logger.log_info` | دالة |
| `ورتشيسترا_دبت_لوجير_سجل_وارن` | `orchestra_dbt.logger.log_warn` | دالة |
| `ورتشيسترا_دبت_موديفي_حدّث_سيليكتورس_يامل` | `orchestra_dbt.modify.update_selectors_yaml` | دالة |
| `ورتشيسترا_دبت_موديفي_ريستور_ملف` | `orchestra_dbt.modify.restore_file` | دالة |
| `ورتشيسترا_دبت_موديفي_سنابشوت_ملف` | `orchestra_dbt.modify.snapshot_file` | دالة |
| `ورتشيسترا_دبت_موديفي_موديفي_دبت_كوماند` | `orchestra_dbt.modify.modify_dbt_command` | دالة |
| `ورتشيسترا_دبت_موديلس_بارسيد_داج` | `orchestra_dbt.models.ParsedDag` | دالة |
| `ورتشيسترا_دبت_موديلس_حالة_ابي_موديل` | `orchestra_dbt.models.StateApiModel` | دالة |
| `ورتشيسترا_دبت_موديلس_حالة_عنصر` | `orchestra_dbt.models.StateItem` | دالة |
| `ورتشيسترا_دبت_موديلس_ساورك_فريشنيس` | `orchestra_dbt.models.SourceFreshness` | دالة |
| `ورتشيسترا_دبت_موديلس_ساورك_نود` | `orchestra_dbt.models.SourceNode` | دالة |
| `ورتشيسترا_دبت_موديلس_فريشنيس` | `orchestra_dbt.models.Freshness` | دالة |
| `ورتشيسترا_دبت_موديلس_فريشنيس_إعداد` | `orchestra_dbt.models.FreshnessConfig` | دالة |
| `ورتشيسترا_دبت_موديلس_ماتيرياليساتيون_نود` | `orchestra_dbt.models.MaterialisationNode` | دالة |
| `ورتشيسترا_دبت_موديلس_نود` | `orchestra_dbt.models.Node` | دالة |
| `ورتشيسترا_دبت_موديلس_نود_نوع` | `orchestra_dbt.models.NodeType` | دالة |
| `ورتشيسترا_دبت_موديلس_يدج` | `orchestra_dbt.models.Edge` | دالة |
| `ورتشيسترا_دبت_وتيلس_حمّل_جسون` | `orchestra_dbt.utils.load_json` | دالة |
| `ورتشيسترا_دبت_وتيلس_حمّل_سيد_بايتات` | `orchestra_dbt.utils.load_seed_bytes` | دالة |
| `ورتشيسترا_دبت_وتيلس_حمّل_يامل` | `orchestra_dbt.utils.load_yaml` | دالة |
| `ورتشيسترا_دبت_وتيلس_ساف_يامل` | `orchestra_dbt.utils.save_yaml` | دالة |
| `ورتشيسترا_دبت_ورتشيسترا_هل_وارن` | `orchestra_dbt.orchestra.is_warn` | دالة |
| `ورتشيسترا_دبت_باتشير_ورتشيسترا_ريوسيد_NODE` | `orchestra_dbt.patcher.ORCHESTRA_REUSED_NODE` | ثابت |
| `ورتشيسترا_دبت_تشيكسوم_MAX_SEED_SIZE_BYTES` | `orchestra_dbt.checksum.MAX_SEED_SIZE_BYTES` | ثابت |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_AZURE` | `orchestra_dbt.state_types.StateBackendKind.AZURE` | ثابت |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_GCS` | `orchestra_dbt.state_types.StateBackendKind.GCS` | ثابت |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_HTTP` | `orchestra_dbt.state_types.StateBackendKind.HTTP` | ثابت |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_LOCAL_FILE` | `orchestra_dbt.state_types.StateBackendKind.LOCAL_FILE` | ثابت |
| `ورتشيسترا_دبت_حالة_أنواع_حالة_باكيند_كيند_S3` | `orchestra_dbt.state_types.StateBackendKind.S3` | ثابت |
| `ورتشيسترا_دبت_كلي_سيرفيك_NAME` | `orchestra_dbt.cli.SERVICE_NAME` | ثابت |
| `ورتشيسترا_دبت_كومباتيبيليتي_سوبورتيد_DBT_CORE_SPEC` | `orchestra_dbt.compatibility.SUPPORTED_DBT_CORE_SPEC` | ثابت |
| `ورتشيسترا_دبت_كونستانتس_MAX_SEED_SIZE_BYTES` | `orchestra_dbt.constants.MAX_SEED_SIZE_BYTES` | ثابت |
| `ورتشيسترا_دبت_كونستانتس_سوبورتيد_DBT_CORE_SPEC` | `orchestra_dbt.constants.SUPPORTED_DBT_CORE_SPEC` | ثابت |
| `ورتشيسترا_دبت_كونستانتس_سيرفيك_NAME` | `orchestra_dbt.constants.SERVICE_NAME` | ثابت |
| `ورتشيسترا_دبت_كونستانتس_ورتشيسترا_ريوسيد_NODE` | `orchestra_dbt.constants.ORCHESTRA_REUSED_NODE` | ثابت |
| `ورتشيسترا_دبت_كونستانتس_ينديريكت_سيليكتيون_كاوتياوس` | `orchestra_dbt.constants.INDIRECT_SELECTION_CAUTIOUS` | ثابت |
| `ورتشيسترا_دبت_لوجير_سيرفيك_NAME` | `orchestra_dbt.logger.SERVICE_NAME` | ثابت |
| `ورتشيسترا_دبت_موديفي_ورتشيسترا_ريوسيد_NODE` | `orchestra_dbt.modify.ORCHESTRA_REUSED_NODE` | ثابت |
| `ورتشيسترا_دبت_موديفي_ينديريكت_سيليكتيون_كاوتياوس` | `orchestra_dbt.modify.INDIRECT_SELECTION_CAUTIOUS` | ثابت |
| `ورتشيسترا_دبت_موديلس_فريشنيس_CLEAN` | `orchestra_dbt.models.Freshness.CLEAN` | ثابت |
| `ورتشيسترا_دبت_موديلس_فريشنيس_DIRTY` | `orchestra_dbt.models.Freshness.DIRTY` | ثابت |
| `ورتشيسترا_دبت_موديلس_نود_نوع_ساورك` | `orchestra_dbt.models.NodeType.SOURCE` | ثابت |
| `ورتشيسترا_دبت_موديلس_نود_نوع_ماتيرياليساتيون` | `orchestra_dbt.models.NodeType.MATERIALISATION` | ثابت |
