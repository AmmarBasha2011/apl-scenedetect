# مكتبة scenedetect للغة APL

مكتبة scenedetect للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scenedetect`.

## التثبيت

```
عمار مكتبة تحميل scenedetect
```

أو من داخل مشروعك:

```apl
استورد scenedetect
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scenedetect`، فلازم تكون متسطبة:

```
pip install scenedetect
```

## الكلمات اللي بتضيفها

**157 عنصراً عربياً** (الدوال: 134، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير` | `scenedetect.stats_manager.StatsManager` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_جلب_ميتريكس` | `scenedetect.stats_manager.StatsManager.get_metrics` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_حمّل_فروم_كسف` | `scenedetect.stats_manager.StatsManager.load_from_csv` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ريجيستير_ميتريكس` | `scenedetect.stats_manager.StatsManager.register_metrics` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ساف_إلى_كسف` | `scenedetect.stats_manager.StatsManager.save_to_csv` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ضبط_ميتريكس` | `scenedetect.stats_manager.StatsManager.set_metrics` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_فاليد_هيدير` | `scenedetect.stats_manager.StatsManager.valid_header` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ميتريكس_يكسيست` | `scenedetect.stats_manager.StatsManager.metrics_exist` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_هل_ساف_ريكويريد` | `scenedetect.stats_manager.StatsManager.is_save_required` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ملف_كوروبت` | `scenedetect.stats_manager.StatsFileCorrupt` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_فرام_متري_ريجيستيريد` | `scenedetect.stats_manager.FrameMetricRegistered` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_فرام_متري_نوت_ريجيستيريد` | `scenedetect.stats_manager.FrameMetricNotRegistered` | دالة |
| `سينيديتيكت_افتح_فيديو` | `scenedetect.open_video` | دالة |
| `سينيديتيكت_اوتبوت_اكتب_سين_قائمة` | `scenedetect.output.write_scene_list` | دالة |
| `سينيديتيكت_اوتبوت_اكتب_سين_قائمة_فكب_7` | `scenedetect.output.write_scene_list_fcp7` | دالة |
| `سينيديتيكت_اوتبوت_اكتب_سين_قائمة_فكبكس` | `scenedetect.output.write_scene_list_fcpx` | دالة |
| `سينيديتيكت_اوتبوت_اكتب_سين_قائمة_هتمل` | `scenedetect.output.write_scene_list_html` | دالة |
| `سينيديتيكت_اوتبوت_اكتب_سين_قائمة_وتيو` | `scenedetect.output.write_scene_list_otio` | دالة |
| `سينيديتيكت_اوتبوت_اكتب_سين_قائمة_يدل` | `scenedetect.output.write_scene_list_edl` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_افتراضي_فورماتير` | `scenedetect.output.video.default_formatter` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_سين_ميتاداتا` | `scenedetect.output.video.SceneMetadata` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_فيديو_ميتاداتا` | `scenedetect.output.video.VideoMetadata` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_قسّم_فيديو_فمبيج` | `scenedetect.output.video.split_video_ffmpeg` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_قسّم_فيديو_مكفميرج` | `scenedetect.output.video.split_video_mkvmerge` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_هل_فمبيج_افيلابل` | `scenedetect.output.video.is_ffmpeg_available` | دالة |
| `سينيديتيكت_اوتبوت_فيديو_هل_مكفميرج_افيلابل` | `scenedetect.output.video.is_mkvmerge_available` | دالة |
| `سينيديتيكت_اوتبوت_يماج_ساف_يماجيس` | `scenedetect.output.image.save_images` | دالة |
| `سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف` | `scenedetect.backends.pyav.VideoStreamAv` | دالة |
| `سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_أغلق` | `scenedetect.backends.pyav.VideoStreamAv.close` | دالة |
| `سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_ابحث` | `scenedetect.backends.pyav.VideoStreamAv.seek` | دالة |
| `سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_اقرأ` | `scenedetect.backends.pyav.VideoStreamAv.read` | دالة |
| `سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_ريسيت` | `scenedetect.backends.pyav.VideoStreamAv.reset` | دالة |
| `سينيديتيكت_باكيندس_كونكات_ساورك_سبان` | `scenedetect.backends.concat.SourceSpan` | دالة |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات` | `scenedetect.backends.concat.VideoStreamConcat` | دالة |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_أغلق` | `scenedetect.backends.concat.VideoStreamConcat.close` | دالة |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_ابحث` | `scenedetect.backends.concat.VideoStreamConcat.seek` | دالة |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_اقرأ` | `scenedetect.backends.concat.VideoStreamConcat.read` | دالة |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_ريسيت` | `scenedetect.backends.concat.VideoStreamConcat.reset` | دالة |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_طبّق_سبان` | `scenedetect.backends.concat.VideoStreamConcat.map_span` | دالة |
| `سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي` | `scenedetect.backends.moviepy.VideoStreamMoviePy` | دالة |
| `سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_أغلق` | `scenedetect.backends.moviepy.VideoStreamMoviePy.close` | دالة |
| `سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_ابحث` | `scenedetect.backends.moviepy.VideoStreamMoviePy.seek` | دالة |
| `سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_اقرأ` | `scenedetect.backends.moviepy.VideoStreamMoviePy.read` | دالة |
| `سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_ريسيت` | `scenedetect.backends.moviepy.VideoStreamMoviePy.reset` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2` | `scenedetect.backends.opencv.VideoStreamCv2` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_أغلق` | `scenedetect.backends.opencv.VideoStreamCv2.close` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_ابحث` | `scenedetect.backends.opencv.VideoStreamCv2.seek` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_اقرأ` | `scenedetect.backends.opencv.VideoStreamCv2.read` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_ريسيت` | `scenedetect.backends.opencv.VideoStreamCv2.reset` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير` | `scenedetect.backends.opencv.VideoCaptureAdapter` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_ابحث` | `scenedetect.backends.opencv.VideoCaptureAdapter.seek` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_اقرأ` | `scenedetect.backends.opencv.VideoCaptureAdapter.read` | دالة |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_ريسيت` | `scenedetect.backends.opencv.VideoCaptureAdapter.reset` | دالة |
| `سينيديتيكت_بلاتفورم_تيمبلات` | `scenedetect.platform.Template` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_اند_إنشاء_مسار` | `scenedetect.platform.get_and_create_path` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_سيستيم_فيرسيون_معلومات` | `scenedetect.platform.get_system_version_info` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_فمبيج_فيرسيون` | `scenedetect.platform.get_ffmpeg_version` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_فمبيج_مسار` | `scenedetect.platform.get_ffmpeg_path` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_كف_2_يموريت_بارامس` | `scenedetect.platform.get_cv2_imwrite_params` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_مكفميرج_فيرسيون` | `scenedetect.platform.get_mkvmerge_version` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_مكفميرج_مسار` | `scenedetect.platform.get_mkvmerge_path` | دالة |
| `سينيديتيكت_بلاتفورم_جلب_ملف_اسم` | `scenedetect.platform.get_file_name` | دالة |
| `سينيديتيكت_بلاتفورم_فاك_تقدم_تسجيل_ريديريكت` | `scenedetect.platform.FakeTqdmLoggingRedirect` | دالة |
| `سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت` | `scenedetect.platform.FakeTqdmObject` | دالة |
| `سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت_أغلق` | `scenedetect.platform.FakeTqdmObject.close` | دالة |
| `سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت_حدّث` | `scenedetect.platform.FakeTqdmObject.update` | دالة |
| `سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت_ضبط_ديسكريبتيون` | `scenedetect.platform.FakeTqdmObject.set_description` | دالة |
| `سينيديتيكت_بلاتفورم_كوماند_تو_لونج` | `scenedetect.platform.CommandTooLong` | دالة |
| `سينيديتيكت_بلاتفورم_هل_ورل` | `scenedetect.platform.is_url` | دالة |
| `سينيديتيكت_بلاتفورم_ينفوك_كوماند` | `scenedetect.platform.invoke_command` | دالة |
| `سينيديتيكت_بلاتفورم_ينيت_لوجير` | `scenedetect.platform.init_logger` | دالة |
| `سينيديتيكت_ديتيكت` | `scenedetect.detect` | دالة |
| `سينيديتيكت_ديتيكتور_سين_ديتيكتور` | `scenedetect.detector.SceneDetector` | دالة |
| `سينيديتيكت_ديتيكتور_سين_ديتيكتور_بروسيس_فرام` | `scenedetect.detector.SceneDetector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتور_سين_ديتيكتور_بوست_بروسيس` | `scenedetect.detector.SceneDetector.post_process` | دالة |
| `سينيديتيكت_ديتيكتور_سين_ديتيكتور_جلب_ميتريكس` | `scenedetect.detector.SceneDetector.get_metrics` | دالة |
| `سينيديتيكت_ديتيكتور_فلاش_صفّي` | `scenedetect.detector.FlashFilter` | دالة |
| `سينيديتيكت_ديتيكتور_فلاش_صفّي_صفّي` | `scenedetect.detector.FlashFilter.filter` | دالة |
| `سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور` | `scenedetect.detectors.adaptive_detector.AdaptiveDetector` | دالة |
| `سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور_بروسيس_فرام` | `scenedetect.detectors.adaptive_detector.AdaptiveDetector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور_جلب_ميتريكس` | `scenedetect.detectors.adaptive_detector.AdaptiveDetector.get_metrics` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_بريديكتور` | `scenedetect.detectors.transnet_v2.Predictor` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_بريديكتور_بوش` | `scenedetect.detectors.transnet_v2.Predictor.push` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور` | `scenedetect.detectors.transnet_v2.TransnetV2Detector` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور_بروسيس_فرام` | `scenedetect.detectors.transnet_v2.TransnetV2Detector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور_بوست_بروسيس` | `scenedetect.detectors.transnet_v2.TransnetV2Detector.post_process` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور_مك_فت` | `scenedetect.detectors.transnet_v2.TransnetV2Detector.mk_ft` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ديتيكتور` | `scenedetect.detectors.transnet_v2.Detector` | دالة |
| `سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ديتيكتور_بوش` | `scenedetect.detectors.transnet_v2.Detector.push` | دالة |
| `سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور` | `scenedetect.detectors.threshold_detector.ThresholdDetector` | دالة |
| `سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_بروسيس_فرام` | `scenedetect.detectors.threshold_detector.ThresholdDetector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_بوست_بروسيس` | `scenedetect.detectors.threshold_detector.ThresholdDetector.post_process` | دالة |
| `سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_جلب_ميتريكس` | `scenedetect.detectors.threshold_detector.ThresholdDetector.get_metrics` | دالة |
| `سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور` | `scenedetect.detectors.content_detector.ContentDetector` | دالة |
| `سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور_بروسيس_فرام` | `scenedetect.detectors.content_detector.ContentDetector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور_جلب_ميتريكس` | `scenedetect.detectors.content_detector.ContentDetector.get_metrics` | دالة |
| `سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور` | `scenedetect.detectors.hash_detector.HashDetector` | دالة |
| `سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور_بروسيس_فرام` | `scenedetect.detectors.hash_detector.HashDetector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور_جلب_ميتريكس` | `scenedetect.detectors.hash_detector.HashDetector.get_metrics` | دالة |
| `سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور_هاش_فرام` | `scenedetect.detectors.hash_detector.HashDetector.hash_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور` | `scenedetect.detectors.histogram_detector.HistogramDetector` | دالة |
| `سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور_بروسيس_فرام` | `scenedetect.detectors.histogram_detector.HistogramDetector.process_frame` | دالة |
| `سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور_جلب_ميتريكس` | `scenedetect.detectors.histogram_detector.HistogramDetector.get_metrics` | دالة |
| `سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور_كالكولات_هيستوجرام` | `scenedetect.detectors.histogram_detector.HistogramDetector.calculate_histogram` | دالة |
| `سينيديتيكت_سين_ماناجير_جلب_سينيس_فروم_كوتس` | `scenedetect.scene_manager.get_scenes_from_cuts` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير` | `scenedetect.scene_manager.SceneManager` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_أضف_ديتيكتور` | `scenedetect.scene_manager.SceneManager.add_detector` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_إيقاف` | `scenedetect.scene_manager.SceneManager.stop` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_امسح` | `scenedetect.scene_manager.SceneManager.clear` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_امسح_ديتيكتورس` | `scenedetect.scene_manager.SceneManager.clear_detectors` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_جلب_سين_قائمة` | `scenedetect.scene_manager.SceneManager.get_scene_list` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_جلب_كوت_قائمة` | `scenedetect.scene_manager.SceneManager.get_cut_list` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_جلب_نوم_ديتيكتورس` | `scenedetect.scene_manager.SceneManager.get_num_detectors` | دالة |
| `سينيديتيكت_سين_ماناجير_سين_ماناجير_ديتيكت_سينيس` | `scenedetect.scene_manager.SceneManager.detect_scenes` | دالة |
| `سينيديتيكت_سين_ماناجير_كومبوت_دونسكال_عامل` | `scenedetect.scene_manager.compute_downscale_factor` | دالة |
| `سينيديتيكت_سين_ماناجير_يكسباند_سينيس_إلى_باوندس` | `scenedetect.scene_manager.expand_scenes_to_bounds` | دالة |
| `سينيديتيكت_فيديو_تدفق_ابحث_خطأ` | `scenedetect.video_stream.SeekError` | دالة |
| `سينيديتيكت_فيديو_تدفق_فرام_معدل_ونافيلابل` | `scenedetect.video_stream.FrameRateUnavailable` | دالة |
| `سينيديتيكت_فيديو_تدفق_فيديو_افتح_فيلور` | `scenedetect.video_stream.VideoOpenFailure` | دالة |
| `سينيديتيكت_فيديو_تدفق_فيديو_تدفق` | `scenedetect.video_stream.VideoStream` | دالة |
| `سينيديتيكت_فيديو_تدفق_فيديو_تدفق_أغلق` | `scenedetect.video_stream.VideoStream.close` | دالة |
| `سينيديتيكت_فيديو_تدفق_فيديو_تدفق_ابحث` | `scenedetect.video_stream.VideoStream.seek` | دالة |
| `سينيديتيكت_فيديو_تدفق_فيديو_تدفق_اقرأ` | `scenedetect.video_stream.VideoStream.read` | دالة |
| `سينيديتيكت_فيديو_تدفق_فيديو_تدفق_ريسيت` | `scenedetect.video_stream.VideoStream.reset` | دالة |
| `سينيديتيكت_كومون_تيميكود` | `scenedetect.common.Timecode` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود` | `scenedetect.common.FrameTimecode` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود_جلب_تيميكود` | `scenedetect.common.FrameTimecode.get_timecode` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود_جلب_ثوانٍ` | `scenedetect.common.FrameTimecode.get_seconds` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود_جلب_فراميرات` | `scenedetect.common.FrameTimecode.get_framerate` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود_جلب_فراميس` | `scenedetect.common.FrameTimecode.get_frames` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود_يكوال_فرام_معدل` | `scenedetect.common.FrameTimecode.equal_frame_rate` | دالة |
| `سينيديتيكت_كومون_فرام_تيميكود_يكوال_فراميرات` | `scenedetect.common.FrameTimecode.equal_framerate` | دالة |
| `سينيديتيكت_كومون_فراميرات_إلى_فراكتيون` | `scenedetect.common.framerate_to_fraction` | دالة |
| `سينيديتيكت_كومون_ينتيربولاتيون` | `scenedetect.common.Interpolation` | دالة |
| `سينيديتيكت_إحصاءات_ماناجير_كولومن_NAME_FRAME_رقم` | `scenedetect.stats_manager.COLUMN_NAME_FRAME_NUMBER` | ثابت |
| `سينيديتيكت_إحصاءات_ماناجير_كولومن_NAME_تيميكود` | `scenedetect.stats_manager.COLUMN_NAME_TIMECODE` | ثابت |
| `سينيديتيكت_باكيندس_بياف_MAX_FPS_DELTA` | `scenedetect.backends.pyav.MAX_FPS_DELTA` | ثابت |
| `سينيديتيكت_باكيندس_بياف_MAX_SEEK_PROBE_فراميس` | `scenedetect.backends.pyav.MAX_SEEK_PROBE_FRAMES` | ثابت |
| `سينيديتيكت_باكيندس_بياف_MAX_كونسيكوتيف_ديكود_فيلوريس` | `scenedetect.backends.pyav.MAX_CONSECUTIVE_DECODE_FAILURES` | ثابت |
| `سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_باكيند_NAME` | `scenedetect.backends.pyav.VideoStreamAv.BACKEND_NAME` | ثابت |
| `سينيديتيكت_باكيندس_كونكات_فراميرات_DELTA_توليرانك` | `scenedetect.backends.concat.FRAMERATE_DELTA_TOLERANCE` | ثابت |
| `سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_باكيند_NAME` | `scenedetect.backends.concat.VideoStreamConcat.BACKEND_NAME` | ثابت |
| `سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_باكيند_NAME` | `scenedetect.backends.moviepy.VideoStreamMoviePy.BACKEND_NAME` | ثابت |
| `سينيديتيكت_باكيندس_وبينكف_IMAGE_تسلسل_يدينتيفير` | `scenedetect.backends.opencv.IMAGE_SEQUENCE_IDENTIFIER` | ثابت |
| `سينيديتيكت_باكيندس_وبينكف_MAX_FPS_DELTA` | `scenedetect.backends.opencv.MAX_FPS_DELTA` | ثابت |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_باكيند_NAME` | `scenedetect.backends.opencv.VideoStreamCv2.BACKEND_NAME` | ثابت |
| `سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_باكيند_NAME` | `scenedetect.backends.opencv.VideoCaptureAdapter.BACKEND_NAME` | ثابت |
| `سينيديتيكت_بلاتفورم_DEBUG_MODE` | `scenedetect.platform.DEBUG_MODE` | ثابت |
| `سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور_ادابتيف_RATIO_KEY_تيمبلات` | `scenedetect.detectors.adaptive_detector.AdaptiveDetector.ADAPTIVE_RATIO_KEY_TEMPLATE` | ثابت |
| `سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_ثريشولد_VALUE_KEY` | `scenedetect.detectors.threshold_detector.ThresholdDetector.THRESHOLD_VALUE_KEY` | ثابت |
| `سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور_FRAME_SCORE_KEY` | `scenedetect.detectors.content_detector.ContentDetector.FRAME_SCORE_KEY` | ثابت |
| `سينيديتيكت_سين_ماناجير_MAX_FRAME_QUEUE_طول` | `scenedetect.scene_manager.MAX_FRAME_QUEUE_LENGTH` | ثابت |
| `سينيديتيكت_سين_ماناجير_MAX_FRAME_SIZE_يرورس` | `scenedetect.scene_manager.MAX_FRAME_SIZE_ERRORS` | ثابت |
| `سينيديتيكت_سين_ماناجير_افتراضي_MIN_WIDTH` | `scenedetect.scene_manager.DEFAULT_MIN_WIDTH` | ثابت |
| `سينيديتيكت_سين_ماناجير_بروجريس_BAR_ديسكريبتيون` | `scenedetect.scene_manager.PROGRESS_BAR_DESCRIPTION` | ثابت |
| `سينيديتيكت_فرام_تيميكود_MAX_FPS_DELTA` | `scenedetect.frame_timecode.MAX_FPS_DELTA` | ثابت |
| `سينيديتيكت_كومون_MAX_FPS_DELTA` | `scenedetect.common.MAX_FPS_DELTA` | ثابت |
