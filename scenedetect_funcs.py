"""مولّد تلقائياً — مكتبة scenedetect لـ APL.

مكتبة scenedetect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scenedetect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCENEDETECT_FUNCS = {
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير": "scenedetect.stats_manager.StatsManager",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_جلب_ميتريكس": "scenedetect.stats_manager.StatsManager.get_metrics",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_حمّل_فروم_كسف": "scenedetect.stats_manager.StatsManager.load_from_csv",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ريجيستير_ميتريكس": "scenedetect.stats_manager.StatsManager.register_metrics",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ساف_إلى_كسف": "scenedetect.stats_manager.StatsManager.save_to_csv",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ضبط_ميتريكس": "scenedetect.stats_manager.StatsManager.set_metrics",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_فاليد_هيدير": "scenedetect.stats_manager.StatsManager.valid_header",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_ميتريكس_يكسيست": "scenedetect.stats_manager.StatsManager.metrics_exist",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ماناجير_هل_ساف_ريكويريد": "scenedetect.stats_manager.StatsManager.is_save_required",
    "سينيديتيكت_إحصاءات_ماناجير_إحصاءات_ملف_كوروبت": "scenedetect.stats_manager.StatsFileCorrupt",
    "سينيديتيكت_إحصاءات_ماناجير_فرام_متري_ريجيستيريد": "scenedetect.stats_manager.FrameMetricRegistered",
    "سينيديتيكت_إحصاءات_ماناجير_فرام_متري_نوت_ريجيستيريد": "scenedetect.stats_manager.FrameMetricNotRegistered",
    "سينيديتيكت_افتح_فيديو": "scenedetect.open_video",
    "سينيديتيكت_اوتبوت_اكتب_سين_قائمة": "scenedetect.output.write_scene_list",
    "سينيديتيكت_اوتبوت_اكتب_سين_قائمة_فكب_7": "scenedetect.output.write_scene_list_fcp7",
    "سينيديتيكت_اوتبوت_اكتب_سين_قائمة_فكبكس": "scenedetect.output.write_scene_list_fcpx",
    "سينيديتيكت_اوتبوت_اكتب_سين_قائمة_هتمل": "scenedetect.output.write_scene_list_html",
    "سينيديتيكت_اوتبوت_اكتب_سين_قائمة_وتيو": "scenedetect.output.write_scene_list_otio",
    "سينيديتيكت_اوتبوت_اكتب_سين_قائمة_يدل": "scenedetect.output.write_scene_list_edl",
    "سينيديتيكت_اوتبوت_فيديو_افتراضي_فورماتير": "scenedetect.output.video.default_formatter",
    "سينيديتيكت_اوتبوت_فيديو_سين_ميتاداتا": "scenedetect.output.video.SceneMetadata",
    "سينيديتيكت_اوتبوت_فيديو_فيديو_ميتاداتا": "scenedetect.output.video.VideoMetadata",
    "سينيديتيكت_اوتبوت_فيديو_قسّم_فيديو_فمبيج": "scenedetect.output.video.split_video_ffmpeg",
    "سينيديتيكت_اوتبوت_فيديو_قسّم_فيديو_مكفميرج": "scenedetect.output.video.split_video_mkvmerge",
    "سينيديتيكت_اوتبوت_فيديو_هل_فمبيج_افيلابل": "scenedetect.output.video.is_ffmpeg_available",
    "سينيديتيكت_اوتبوت_فيديو_هل_مكفميرج_افيلابل": "scenedetect.output.video.is_mkvmerge_available",
    "سينيديتيكت_اوتبوت_يماج_ساف_يماجيس": "scenedetect.output.image.save_images",
    "سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف": "scenedetect.backends.pyav.VideoStreamAv",
    "سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_أغلق": "scenedetect.backends.pyav.VideoStreamAv.close",
    "سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_ابحث": "scenedetect.backends.pyav.VideoStreamAv.seek",
    "سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_اقرأ": "scenedetect.backends.pyav.VideoStreamAv.read",
    "سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_ريسيت": "scenedetect.backends.pyav.VideoStreamAv.reset",
    "سينيديتيكت_باكيندس_كونكات_ساورك_سبان": "scenedetect.backends.concat.SourceSpan",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات": "scenedetect.backends.concat.VideoStreamConcat",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_أغلق": "scenedetect.backends.concat.VideoStreamConcat.close",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_ابحث": "scenedetect.backends.concat.VideoStreamConcat.seek",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_اقرأ": "scenedetect.backends.concat.VideoStreamConcat.read",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_ريسيت": "scenedetect.backends.concat.VideoStreamConcat.reset",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_طبّق_سبان": "scenedetect.backends.concat.VideoStreamConcat.map_span",
    "سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي": "scenedetect.backends.moviepy.VideoStreamMoviePy",
    "سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_أغلق": "scenedetect.backends.moviepy.VideoStreamMoviePy.close",
    "سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_ابحث": "scenedetect.backends.moviepy.VideoStreamMoviePy.seek",
    "سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_اقرأ": "scenedetect.backends.moviepy.VideoStreamMoviePy.read",
    "سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_ريسيت": "scenedetect.backends.moviepy.VideoStreamMoviePy.reset",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2": "scenedetect.backends.opencv.VideoStreamCv2",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_أغلق": "scenedetect.backends.opencv.VideoStreamCv2.close",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_ابحث": "scenedetect.backends.opencv.VideoStreamCv2.seek",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_اقرأ": "scenedetect.backends.opencv.VideoStreamCv2.read",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_ريسيت": "scenedetect.backends.opencv.VideoStreamCv2.reset",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير": "scenedetect.backends.opencv.VideoCaptureAdapter",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_ابحث": "scenedetect.backends.opencv.VideoCaptureAdapter.seek",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_اقرأ": "scenedetect.backends.opencv.VideoCaptureAdapter.read",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_ريسيت": "scenedetect.backends.opencv.VideoCaptureAdapter.reset",
    "سينيديتيكت_بلاتفورم_تيمبلات": "scenedetect.platform.Template",
    "سينيديتيكت_بلاتفورم_جلب_اند_إنشاء_مسار": "scenedetect.platform.get_and_create_path",
    "سينيديتيكت_بلاتفورم_جلب_سيستيم_فيرسيون_معلومات": "scenedetect.platform.get_system_version_info",
    "سينيديتيكت_بلاتفورم_جلب_فمبيج_فيرسيون": "scenedetect.platform.get_ffmpeg_version",
    "سينيديتيكت_بلاتفورم_جلب_فمبيج_مسار": "scenedetect.platform.get_ffmpeg_path",
    "سينيديتيكت_بلاتفورم_جلب_كف_2_يموريت_بارامس": "scenedetect.platform.get_cv2_imwrite_params",
    "سينيديتيكت_بلاتفورم_جلب_مكفميرج_فيرسيون": "scenedetect.platform.get_mkvmerge_version",
    "سينيديتيكت_بلاتفورم_جلب_مكفميرج_مسار": "scenedetect.platform.get_mkvmerge_path",
    "سينيديتيكت_بلاتفورم_جلب_ملف_اسم": "scenedetect.platform.get_file_name",
    "سينيديتيكت_بلاتفورم_فاك_تقدم_تسجيل_ريديريكت": "scenedetect.platform.FakeTqdmLoggingRedirect",
    "سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت": "scenedetect.platform.FakeTqdmObject",
    "سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت_أغلق": "scenedetect.platform.FakeTqdmObject.close",
    "سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت_حدّث": "scenedetect.platform.FakeTqdmObject.update",
    "سينيديتيكت_بلاتفورم_فاك_تقدم_وبجيكت_ضبط_ديسكريبتيون": "scenedetect.platform.FakeTqdmObject.set_description",
    "سينيديتيكت_بلاتفورم_كوماند_تو_لونج": "scenedetect.platform.CommandTooLong",
    "سينيديتيكت_بلاتفورم_هل_ورل": "scenedetect.platform.is_url",
    "سينيديتيكت_بلاتفورم_ينفوك_كوماند": "scenedetect.platform.invoke_command",
    "سينيديتيكت_بلاتفورم_ينيت_لوجير": "scenedetect.platform.init_logger",
    "سينيديتيكت_ديتيكت": "scenedetect.detect",
    "سينيديتيكت_ديتيكتور_سين_ديتيكتور": "scenedetect.detector.SceneDetector",
    "سينيديتيكت_ديتيكتور_سين_ديتيكتور_بروسيس_فرام": "scenedetect.detector.SceneDetector.process_frame",
    "سينيديتيكت_ديتيكتور_سين_ديتيكتور_بوست_بروسيس": "scenedetect.detector.SceneDetector.post_process",
    "سينيديتيكت_ديتيكتور_سين_ديتيكتور_جلب_ميتريكس": "scenedetect.detector.SceneDetector.get_metrics",
    "سينيديتيكت_ديتيكتور_فلاش_صفّي": "scenedetect.detector.FlashFilter",
    "سينيديتيكت_ديتيكتور_فلاش_صفّي_صفّي": "scenedetect.detector.FlashFilter.filter",
    "سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور": "scenedetect.detectors.adaptive_detector.AdaptiveDetector",
    "سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور_بروسيس_فرام": "scenedetect.detectors.adaptive_detector.AdaptiveDetector.process_frame",
    "سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور_جلب_ميتريكس": "scenedetect.detectors.adaptive_detector.AdaptiveDetector.get_metrics",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_بريديكتور": "scenedetect.detectors.transnet_v2.Predictor",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_بريديكتور_بوش": "scenedetect.detectors.transnet_v2.Predictor.push",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور": "scenedetect.detectors.transnet_v2.TransnetV2Detector",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور_بروسيس_فرام": "scenedetect.detectors.transnet_v2.TransnetV2Detector.process_frame",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور_بوست_بروسيس": "scenedetect.detectors.transnet_v2.TransnetV2Detector.post_process",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ترانسنيت_V_2_ديتيكتور_مك_فت": "scenedetect.detectors.transnet_v2.TransnetV2Detector.mk_ft",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ديتيكتور": "scenedetect.detectors.transnet_v2.Detector",
    "سينيديتيكت_ديتيكتورس_ترانسنيت_ف_2_ديتيكتور_بوش": "scenedetect.detectors.transnet_v2.Detector.push",
    "سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور": "scenedetect.detectors.threshold_detector.ThresholdDetector",
    "سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_بروسيس_فرام": "scenedetect.detectors.threshold_detector.ThresholdDetector.process_frame",
    "سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_بوست_بروسيس": "scenedetect.detectors.threshold_detector.ThresholdDetector.post_process",
    "سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_جلب_ميتريكس": "scenedetect.detectors.threshold_detector.ThresholdDetector.get_metrics",
    "سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور": "scenedetect.detectors.content_detector.ContentDetector",
    "سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور_بروسيس_فرام": "scenedetect.detectors.content_detector.ContentDetector.process_frame",
    "سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور_جلب_ميتريكس": "scenedetect.detectors.content_detector.ContentDetector.get_metrics",
    "سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور": "scenedetect.detectors.hash_detector.HashDetector",
    "سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور_بروسيس_فرام": "scenedetect.detectors.hash_detector.HashDetector.process_frame",
    "سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور_جلب_ميتريكس": "scenedetect.detectors.hash_detector.HashDetector.get_metrics",
    "سينيديتيكت_ديتيكتورس_هاش_ديتيكتور_هاش_ديتيكتور_هاش_فرام": "scenedetect.detectors.hash_detector.HashDetector.hash_frame",
    "سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور": "scenedetect.detectors.histogram_detector.HistogramDetector",
    "سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور_بروسيس_فرام": "scenedetect.detectors.histogram_detector.HistogramDetector.process_frame",
    "سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور_جلب_ميتريكس": "scenedetect.detectors.histogram_detector.HistogramDetector.get_metrics",
    "سينيديتيكت_ديتيكتورس_هيستوجرام_ديتيكتور_هيستوجرام_ديتيكتور_كالكولات_هيستوجرام": "scenedetect.detectors.histogram_detector.HistogramDetector.calculate_histogram",
    "سينيديتيكت_سين_ماناجير_جلب_سينيس_فروم_كوتس": "scenedetect.scene_manager.get_scenes_from_cuts",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير": "scenedetect.scene_manager.SceneManager",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_أضف_ديتيكتور": "scenedetect.scene_manager.SceneManager.add_detector",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_إيقاف": "scenedetect.scene_manager.SceneManager.stop",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_امسح": "scenedetect.scene_manager.SceneManager.clear",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_امسح_ديتيكتورس": "scenedetect.scene_manager.SceneManager.clear_detectors",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_جلب_سين_قائمة": "scenedetect.scene_manager.SceneManager.get_scene_list",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_جلب_كوت_قائمة": "scenedetect.scene_manager.SceneManager.get_cut_list",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_جلب_نوم_ديتيكتورس": "scenedetect.scene_manager.SceneManager.get_num_detectors",
    "سينيديتيكت_سين_ماناجير_سين_ماناجير_ديتيكت_سينيس": "scenedetect.scene_manager.SceneManager.detect_scenes",
    "سينيديتيكت_سين_ماناجير_كومبوت_دونسكال_عامل": "scenedetect.scene_manager.compute_downscale_factor",
    "سينيديتيكت_سين_ماناجير_يكسباند_سينيس_إلى_باوندس": "scenedetect.scene_manager.expand_scenes_to_bounds",
    "سينيديتيكت_فيديو_تدفق_ابحث_خطأ": "scenedetect.video_stream.SeekError",
    "سينيديتيكت_فيديو_تدفق_فرام_معدل_ونافيلابل": "scenedetect.video_stream.FrameRateUnavailable",
    "سينيديتيكت_فيديو_تدفق_فيديو_افتح_فيلور": "scenedetect.video_stream.VideoOpenFailure",
    "سينيديتيكت_فيديو_تدفق_فيديو_تدفق": "scenedetect.video_stream.VideoStream",
    "سينيديتيكت_فيديو_تدفق_فيديو_تدفق_أغلق": "scenedetect.video_stream.VideoStream.close",
    "سينيديتيكت_فيديو_تدفق_فيديو_تدفق_ابحث": "scenedetect.video_stream.VideoStream.seek",
    "سينيديتيكت_فيديو_تدفق_فيديو_تدفق_اقرأ": "scenedetect.video_stream.VideoStream.read",
    "سينيديتيكت_فيديو_تدفق_فيديو_تدفق_ريسيت": "scenedetect.video_stream.VideoStream.reset",
    "سينيديتيكت_كومون_تيميكود": "scenedetect.common.Timecode",
    "سينيديتيكت_كومون_فرام_تيميكود": "scenedetect.common.FrameTimecode",
    "سينيديتيكت_كومون_فرام_تيميكود_جلب_تيميكود": "scenedetect.common.FrameTimecode.get_timecode",
    "سينيديتيكت_كومون_فرام_تيميكود_جلب_ثوانٍ": "scenedetect.common.FrameTimecode.get_seconds",
    "سينيديتيكت_كومون_فرام_تيميكود_جلب_فراميرات": "scenedetect.common.FrameTimecode.get_framerate",
    "سينيديتيكت_كومون_فرام_تيميكود_جلب_فراميس": "scenedetect.common.FrameTimecode.get_frames",
    "سينيديتيكت_كومون_فرام_تيميكود_يكوال_فرام_معدل": "scenedetect.common.FrameTimecode.equal_frame_rate",
    "سينيديتيكت_كومون_فرام_تيميكود_يكوال_فراميرات": "scenedetect.common.FrameTimecode.equal_framerate",
    "سينيديتيكت_كومون_فراميرات_إلى_فراكتيون": "scenedetect.common.framerate_to_fraction",
    "سينيديتيكت_كومون_ينتيربولاتيون": "scenedetect.common.Interpolation",
}

SCENEDETECT_CONSTS = {
    "سينيديتيكت_إحصاءات_ماناجير_كولومن_NAME_FRAME_رقم": "scenedetect.stats_manager.COLUMN_NAME_FRAME_NUMBER",
    "سينيديتيكت_إحصاءات_ماناجير_كولومن_NAME_تيميكود": "scenedetect.stats_manager.COLUMN_NAME_TIMECODE",
    "سينيديتيكت_باكيندس_بياف_MAX_FPS_DELTA": "scenedetect.backends.pyav.MAX_FPS_DELTA",
    "سينيديتيكت_باكيندس_بياف_MAX_SEEK_PROBE_فراميس": "scenedetect.backends.pyav.MAX_SEEK_PROBE_FRAMES",
    "سينيديتيكت_باكيندس_بياف_MAX_كونسيكوتيف_ديكود_فيلوريس": "scenedetect.backends.pyav.MAX_CONSECUTIVE_DECODE_FAILURES",
    "سينيديتيكت_باكيندس_بياف_فيديو_تدفق_اف_باكيند_NAME": "scenedetect.backends.pyav.VideoStreamAv.BACKEND_NAME",
    "سينيديتيكت_باكيندس_كونكات_فراميرات_DELTA_توليرانك": "scenedetect.backends.concat.FRAMERATE_DELTA_TOLERANCE",
    "سينيديتيكت_باكيندس_كونكات_فيديو_تدفق_كونكات_باكيند_NAME": "scenedetect.backends.concat.VideoStreamConcat.BACKEND_NAME",
    "سينيديتيكت_باكيندس_موفيبي_فيديو_تدفق_موفي_بي_باكيند_NAME": "scenedetect.backends.moviepy.VideoStreamMoviePy.BACKEND_NAME",
    "سينيديتيكت_باكيندس_وبينكف_IMAGE_تسلسل_يدينتيفير": "scenedetect.backends.opencv.IMAGE_SEQUENCE_IDENTIFIER",
    "سينيديتيكت_باكيندس_وبينكف_MAX_FPS_DELTA": "scenedetect.backends.opencv.MAX_FPS_DELTA",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_تدفق_كف_2_باكيند_NAME": "scenedetect.backends.opencv.VideoStreamCv2.BACKEND_NAME",
    "سينيديتيكت_باكيندس_وبينكف_فيديو_كابتور_ادابتير_باكيند_NAME": "scenedetect.backends.opencv.VideoCaptureAdapter.BACKEND_NAME",
    "سينيديتيكت_بلاتفورم_DEBUG_MODE": "scenedetect.platform.DEBUG_MODE",
    "سينيديتيكت_ديتيكتورس_ادابتيف_ديتيكتور_ادابتيف_ديتيكتور_ادابتيف_RATIO_KEY_تيمبلات": "scenedetect.detectors.adaptive_detector.AdaptiveDetector.ADAPTIVE_RATIO_KEY_TEMPLATE",
    "سينيديتيكت_ديتيكتورس_ثريشولد_ديتيكتور_ثريشولد_ديتيكتور_ثريشولد_VALUE_KEY": "scenedetect.detectors.threshold_detector.ThresholdDetector.THRESHOLD_VALUE_KEY",
    "سينيديتيكت_ديتيكتورس_كونتينت_ديتيكتور_كونتينت_ديتيكتور_FRAME_SCORE_KEY": "scenedetect.detectors.content_detector.ContentDetector.FRAME_SCORE_KEY",
    "سينيديتيكت_سين_ماناجير_MAX_FRAME_QUEUE_طول": "scenedetect.scene_manager.MAX_FRAME_QUEUE_LENGTH",
    "سينيديتيكت_سين_ماناجير_MAX_FRAME_SIZE_يرورس": "scenedetect.scene_manager.MAX_FRAME_SIZE_ERRORS",
    "سينيديتيكت_سين_ماناجير_افتراضي_MIN_WIDTH": "scenedetect.scene_manager.DEFAULT_MIN_WIDTH",
    "سينيديتيكت_سين_ماناجير_بروجريس_BAR_ديسكريبتيون": "scenedetect.scene_manager.PROGRESS_BAR_DESCRIPTION",
    "سينيديتيكت_فرام_تيميكود_MAX_FPS_DELTA": "scenedetect.frame_timecode.MAX_FPS_DELTA",
    "سينيديتيكت_كومون_MAX_FPS_DELTA": "scenedetect.common.MAX_FPS_DELTA",
}

IMPORT_MODULES = ['scenedetect', 'scenedetect.backends.concat', 'scenedetect.backends.moviepy', 'scenedetect.backends.opencv', 'scenedetect.backends.pyav', 'scenedetect.common', 'scenedetect.detector', 'scenedetect.detectors.adaptive_detector', 'scenedetect.detectors.content_detector', 'scenedetect.detectors.hash_detector', 'scenedetect.detectors.histogram_detector', 'scenedetect.detectors.threshold_detector', 'scenedetect.detectors.transnet_v2', 'scenedetect.frame_timecode', 'scenedetect.output', 'scenedetect.output.image', 'scenedetect.output.video', 'scenedetect.platform', 'scenedetect.scene_manager', 'scenedetect.stats_manager', 'scenedetect.video_stream']
IMPORT_CHECK = r"(?<![\w.])(?:scenedetect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCENEDETECT_HELP = [
    "# scenedetect - مكتبة scenedetect للغة APL",
]

_SCENEDETECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scenedetect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCENEDETECT_CONSTS:
        return SCENEDETECT_CONSTS[word]
    if word in SCENEDETECT_FUNCS:
        return SCENEDETECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCENEDETECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCENEDETECT_TOKEN.sub(_scenedetect_replace, text)
