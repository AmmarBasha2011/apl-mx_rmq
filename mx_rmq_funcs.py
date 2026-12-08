"""مولّد تلقائياً — مكتبة mx_rmq لـ APL.

مكتبة mx_rmq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mx_rmq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MX_RMQ_FUNCS = {
    "مكس_رمق_إعداد_MQ_إعداد": "mx_rmq.config.MQConfig",
    "مكس_رمق_إعداد_MQ_إعداد_فاليدات_إعادة_محاولة_ديليس": "mx_rmq.config.MQConfig.validate_retry_delays",
    "مكس_رمق_إعداد_MQ_إعداد_فاليدات_تاسك_كويوي_حجم": "mx_rmq.config.MQConfig.validate_task_queue_size",
    "مكس_رمق_إعداد_MQ_إعداد_فاليدات_ريديس_بورت": "mx_rmq.config.MQConfig.validate_redis_port",
    "مكس_رمق_إعداد_MQ_إعداد_فاليدات_سجل_ليفيل": "mx_rmq.config.MQConfig.validate_log_level",
    "مكس_رمق_إعداد_MQ_إعداد_فاليدات_كويوي_بريفيكس": "mx_rmq.config.MQConfig.validate_queue_prefix",
    "مكس_رمق_ستوراج_كونيكتيون_ماناجير_ريديس_كونيكتيون_ماناجير": "mx_rmq.storage.connection_manager.RedisConnectionManager",
    "مكس_رمق_ستوراج_كونيكتيون_ماناجير_ريديس_كونيكتيون_ماناجير_كلينوب": "mx_rmq.storage.connection_manager.RedisConnectionManager.cleanup",
    "مكس_رمق_ستوراج_كونيكتيون_ماناجير_ريديس_كونيكتيون_ماناجير_ينيتياليز_كونيكتيون": "mx_rmq.storage.connection_manager.RedisConnectionManager.initialize_connection",
    "مكس_رمق_ستوراج_لوا_ماناجير_لوا_سكريبت_ماناجير": "mx_rmq.storage.lua_manager.LuaScriptManager",
    "مكس_رمق_ستوراج_لوا_ماناجير_لوا_سكريبت_ماناجير_حمّل_سكريبتس": "mx_rmq.storage.lua_manager.LuaScriptManager.load_scripts",
    "مكس_رمق_سجل_إعداد_سيتوب_برودوكتيون_لوجير": "mx_rmq.log_config.setup_production_logger",
    "مكس_رمق_سجل_إعداد_سيتوب_سيمبل_لوجير": "mx_rmq.log_config.setup_simple_logger",
    "مكس_رمق_سجل_إعداد_سيتوب_لوجير": "mx_rmq.log_config.setup_logger",
    "مكس_رمق_سجل_إعداد_كونفيجور_مكس_رمق_تسجيل": "mx_rmq.log_config.configure_mx_rmq_logging",
    "مكس_رمق_سيجنال_هاندلير_إنشاء_كويوي_سيجنال_هاندلير": "mx_rmq.signal_handler.create_queue_signal_handler",
    "مكس_رمق_سيجنال_هاندلير_سيجنال_هاندلير": "mx_rmq.signal_handler.SignalHandler",
    "مكس_رمق_سيجنال_هاندلير_سيجنال_هاندلير_ونينستال": "mx_rmq.signal_handler.SignalHandler.uninstall",
    "مكس_رمق_سيجنال_هاندلير_سيجنال_هاندلير_ينستال": "mx_rmq.signal_handler.SignalHandler.install",
    "مكس_رمق_كور_ديسباتش_تاسك_عنصر": "mx_rmq.core.dispatch.TaskItem",
    "مكس_رمق_كور_ديسباتش_ديسباتش_سيرفيك": "mx_rmq.core.dispatch.DispatchService",
    "مكس_رمق_كور_ديسباتش_ديسباتش_سيرفيك_ديسباتش_ميساجيس": "mx_rmq.core.dispatch.DispatchService.dispatch_messages",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك": "mx_rmq.core.schedule.ScheduleService",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_إيقاف_تأخير_بروسيسينج": "mx_rmq.core.schedule.ScheduleService.stop_delay_processing",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_بروسيس_تأخير_ميساجيس": "mx_rmq.core.schedule.ScheduleService.process_delay_messages",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_بوبسوب_ليستينير": "mx_rmq.core.schedule.ScheduleService.pubsub_listener",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_بيريوديك_فالباك": "mx_rmq.core.schedule.ScheduleService.periodic_fallback",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_تأخير_ستشيدولير_لوب": "mx_rmq.core.schedule.ScheduleService.delay_scheduler_loop",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_تري_بروسيس_منتهي_تاسكس": "mx_rmq.core.schedule.ScheduleService.try_process_expired_tasks",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_سيستيم_مونيتور": "mx_rmq.core.schedule.ScheduleService.system_monitor",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_مونيتور_بروسيسينج_كويويس": "mx_rmq.core.schedule.ScheduleService.monitor_processing_queues",
    "مكس_رمق_كور_ستشيدول_ستشيدول_سيرفيك_مونيتور_منتهي_ميساجيس": "mx_rmq.core.schedule.ScheduleService.monitor_expired_messages",
    "مكس_رمق_كور_كونتيكست_كويوي_كونتيكست": "mx_rmq.core.context.QueueContext",
    "مكس_رمق_كور_كونتيكست_كويوي_كونتيكست_جلب_جلوبال_توبيك_مفتاح": "mx_rmq.core.context.QueueContext.get_global_topic_key",
    "مكس_رمق_كور_كونتيكست_كويوي_كونتيكست_جلب_جلوبال_مفتاح": "mx_rmq.core.context.QueueContext.get_global_key",
    "مكس_رمق_كور_كونتيكست_كويوي_كونتيكست_ريجيستير_هاندلير": "mx_rmq.core.context.QueueContext.register_handler",
    "مكس_رمق_كور_كونتيكست_كويوي_كونتيكست_هل_رونينج": "mx_rmq.core.context.QueueContext.is_running",
    "مكس_رمق_كور_كونسومير_كونسومير_سيرفيك": "mx_rmq.core.consumer.ConsumerService",
    "مكس_رمق_كور_كونسومير_كونسومير_سيرفيك_استهلك_ميساجيس": "mx_rmq.core.consumer.ConsumerService.consume_messages",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك": "mx_rmq.core.lifecycle.MessageLifecycleService",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك_إعادة_محاولة_ميساج": "mx_rmq.core.lifecycle.MessageLifecycleService.retry_message",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك_كومبليت_ميساج": "mx_rmq.core.lifecycle.MessageLifecycleService.complete_message",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك_موف_إلى_ديد_ليتير_كويوي": "mx_rmq.core.lifecycle.MessageLifecycleService.move_to_dead_letter_queue",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك_هاندل_ستوك_ميساج": "mx_rmq.core.lifecycle.MessageLifecycleService.handle_stuck_message",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك_هاندل_منتهي_ميساج": "mx_rmq.core.lifecycle.MessageLifecycleService.handle_expired_message",
    "مكس_رمق_كور_ليفيسيكل_ميساج_ليفيسيكل_سيرفيك_هاندل_ميساج_فيلور": "mx_rmq.core.lifecycle.MessageLifecycleService.handle_message_failure",
    "مكس_رمق_كونستانتس_توبيك_مفاتيح": "mx_rmq.constants.TopicKeys",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح": "mx_rmq.constants.GlobalKeys",
    "مكس_رمق_كونستانتس_مفتاح_ناميسباك": "mx_rmq.constants.KeyNamespace",
    "مكس_رمق_كونستانتس_مفتاح_ناميسباك_جلب_توبيك_مفتاح_ديسكريبتيون": "mx_rmq.constants.KeyNamespace.get_topic_key_description",
    "مكس_رمق_كونستانتس_مفتاح_ناميسباك_جلب_جلوبال_مفتاح_ديسكريبتيون": "mx_rmq.constants.KeyNamespace.get_global_key_description",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي": "mx_rmq.queue.RedisMessageQueue",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_إيقاف": "mx_rmq.queue.RedisMessageQueue.stop",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_بدء": "mx_rmq.queue.RedisMessageQueue.start",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_بدء_باكجراوند": "mx_rmq.queue.RedisMessageQueue.start_background",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_برودوك": "mx_rmq.queue.RedisMessageQueue.produce",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_جلب_سيرفيك_ستاتوس": "mx_rmq.queue.RedisMessageQueue.get_service_status",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_ريجيستير_هاندلير": "mx_rmq.queue.RedisMessageQueue.register_handler",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_شغّل": "mx_rmq.queue.RedisMessageQueue.run",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_كلينوب": "mx_rmq.queue.RedisMessageQueue.cleanup",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_هل_رونينج": "mx_rmq.queue.RedisMessageQueue.is_running",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_هيلث_تشيك": "mx_rmq.queue.RedisMessageQueue.health_check",
    "مكس_رمق_كويوي_ريديس_ميساج_كويوي_ينيتياليز": "mx_rmq.queue.RedisMessageQueue.initialize",
    "مكس_رمق_كويوي_كويوي_ميتريكس": "mx_rmq.queue.QueueMetrics",
    "مكس_رمق_مونيتورينج_ميتريكس_بروسيسينج_ميتريكس": "mx_rmq.monitoring.metrics.ProcessingMetrics",
    "مكس_رمق_مونيتورينج_ميتريكس_كويوي_ميتريكس": "mx_rmq.monitoring.metrics.QueueMetrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور": "mx_rmq.monitoring.metrics.MetricsCollector",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_امسح_هيستوري": "mx_rmq.monitoring.metrics.MetricsCollector.clear_history",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_بدء_بروسيسينج": "mx_rmq.monitoring.metrics.MetricsCollector.start_processing",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_جلب_بروسيسينج_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.get_processing_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_جلب_كل_بروسيسينج_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.get_all_processing_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_جلب_كل_كويوي_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.get_all_queue_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_جلب_كويوي_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.get_queue_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_جلب_ميتريكس_هيستوري": "mx_rmq.monitoring.metrics.MetricsCollector.get_metrics_history",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريسيت_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.reset_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_تأخير_ميساج": "mx_rmq.monitoring.metrics.MetricsCollector.record_delay_message",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_ميساج_برودوسيد": "mx_rmq.monitoring.metrics.MetricsCollector.record_message_produced",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_ميساج_ديد_ليتير": "mx_rmq.monitoring.metrics.MetricsCollector.record_message_dead_letter",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_ميساج_ريتريد": "mx_rmq.monitoring.metrics.MetricsCollector.record_message_retried",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_ميساج_فيليد": "mx_rmq.monitoring.metrics.MetricsCollector.record_message_failed",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_ميساج_كومبليتيد": "mx_rmq.monitoring.metrics.MetricsCollector.record_message_completed",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_ريكورد_ميساج_كونسوميد": "mx_rmq.monitoring.metrics.MetricsCollector.record_message_consumed",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_كوليكت_بروسيسينج_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.collect_processing_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_كوليكت_تأخير_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.collect_delay_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_كوليكت_ثراوغبوت_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.collect_throughput_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_كوليكت_خطأ_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.collect_error_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_كوليكت_كل_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.collect_all_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_كوليكت_كويوي_ميتريكس": "mx_rmq.monitoring.metrics.MetricsCollector.collect_queue_metrics",
    "مكس_رمق_مونيتورينج_ميتريكس_ميتريكس_كوليكتور_نهاية_بروسيسينج": "mx_rmq.monitoring.metrics.MetricsCollector.end_processing",
    "مكس_رمق_ميساج_ميساج": "mx_rmq.message.Message",
    "مكس_رمق_ميساج_ميساج_بريوريتي": "mx_rmq.message.MessagePriority",
    "مكس_رمق_ميساج_ميساج_جلب_إعادة_محاولة_تأخير": "mx_rmq.message.Message.get_retry_delay",
    "مكس_رمق_ميساج_ميساج_ستاتوس": "mx_rmq.message.MessageStatus",
    "مكس_رمق_ميساج_ميساج_فاليدات_بيلود": "mx_rmq.message.Message.validate_payload",
    "مكس_رمق_ميساج_ميساج_فاليدات_توبيك": "mx_rmq.message.Message.validate_topic",
    "مكس_رمق_ميساج_ميساج_كان_إعادة_محاولة": "mx_rmq.message.Message.can_retry",
    "مكس_رمق_ميساج_ميساج_مارك_إعادة_محاولة": "mx_rmq.message.Message.mark_retry",
    "مكس_رمق_ميساج_ميساج_مارك_بروسيسينج": "mx_rmq.message.Message.mark_processing",
    "مكس_رمق_ميساج_ميساج_مارك_ديد_ليتير": "mx_rmq.message.Message.mark_dead_letter",
    "مكس_رمق_ميساج_ميساج_مارك_ستوك": "mx_rmq.message.Message.mark_stuck",
    "مكس_رمق_ميساج_ميساج_مارك_كومبليتيد": "mx_rmq.message.Message.mark_completed",
    "مكس_رمق_ميساج_ميساج_ميتا": "mx_rmq.message.MessageMeta",
    "مكس_رمق_ميساج_ميساج_هل_منتهي": "mx_rmq.message.Message.is_expired",
}

MX_RMQ_CONSTS = {
    "مكس_رمق_كور_ديسباتش_ERROR_ريكوفيري_SLEEP_ثوانٍ": "mx_rmq.core.dispatch.ERROR_RECOVERY_SLEEP_SECONDS",
    "مكس_رمق_كور_ديسباتش_ERROR_ميساج_MAX_طول": "mx_rmq.core.dispatch.ERROR_MESSAGE_MAX_LENGTH",
    "مكس_رمق_كور_ديسباتش_REDIS_فيتور_NOT_سوبورتيد": "mx_rmq.core.dispatch.REDIS_FEATURE_NOT_SUPPORTED",
    "مكس_رمق_كور_ديسباتش_REDIS_فيتور_سوبورتيد": "mx_rmq.core.dispatch.REDIS_FEATURE_SUPPORTED",
    "مكس_رمق_كور_ديسباتش_بلموف_مهلة": "mx_rmq.core.dispatch.BLMOVE_TIMEOUT",
    "مكس_رمق_كونستانتس_توبيك_مفاتيح_بروسيسينج": "mx_rmq.constants.TopicKeys.PROCESSING",
    "مكس_رمق_كونستانتس_توبيك_مفاتيح_بيندينج": "mx_rmq.constants.TopicKeys.PENDING",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_DELAY_TASKS": "mx_rmq.constants.GlobalKeys.DELAY_TASKS",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_DELAY_بوبسوب_تشانيل": "mx_rmq.constants.GlobalKeys.DELAY_PUBSUB_CHANNEL",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_DLQ_QUEUE": "mx_rmq.constants.GlobalKeys.DLQ_QUEUE",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_DLQ_بيلود_MAP": "mx_rmq.constants.GlobalKeys.DLQ_PAYLOAD_MAP",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_PARSE_ERROR_QUEUE": "mx_rmq.constants.GlobalKeys.PARSE_ERROR_QUEUE",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_PARSE_ERROR_بيلود_MAP": "mx_rmq.constants.GlobalKeys.PARSE_ERROR_PAYLOAD_MAP",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_انتهاء_مونيتور": "mx_rmq.constants.GlobalKeys.EXPIRE_MONITOR",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_بيلود_MAP": "mx_rmq.constants.GlobalKeys.PAYLOAD_MAP",
    "مكس_رمق_كونستانتس_جلوبال_مفاتيح_ميتريكس": "mx_rmq.constants.GlobalKeys.METRICS",
    "مكس_رمق_ميساج_ميساج_بريوريتي_HIGH": "mx_rmq.message.MessagePriority.HIGH",
    "مكس_رمق_ميساج_ميساج_بريوريتي_LOW": "mx_rmq.message.MessagePriority.LOW",
    "مكس_رمق_ميساج_ميساج_بريوريتي_نورمال": "mx_rmq.message.MessagePriority.NORMAL",
    "مكس_رمق_ميساج_ميساج_ستاتوس_DEAD_ليتير": "mx_rmq.message.MessageStatus.DEAD_LETTER",
    "مكس_رمق_ميساج_ميساج_ستاتوس_STUCK_مهلة": "mx_rmq.message.MessageStatus.STUCK_TIMEOUT",
    "مكس_رمق_ميساج_ميساج_ستاتوس_بروسيسينج": "mx_rmq.message.MessageStatus.PROCESSING",
    "مكس_رمق_ميساج_ميساج_ستاتوس_بيندينج": "mx_rmq.message.MessageStatus.PENDING",
    "مكس_رمق_ميساج_ميساج_ستاتوس_ريترينج": "mx_rmq.message.MessageStatus.RETRYING",
    "مكس_رمق_ميساج_ميساج_ستاتوس_كومبليتيد": "mx_rmq.message.MessageStatus.COMPLETED",
}

IMPORT_MODULES = ['mx_rmq', 'mx_rmq.config', 'mx_rmq.constants', 'mx_rmq.core.consumer', 'mx_rmq.core.context', 'mx_rmq.core.dispatch', 'mx_rmq.core.lifecycle', 'mx_rmq.core.schedule', 'mx_rmq.log_config', 'mx_rmq.message', 'mx_rmq.monitoring.metrics', 'mx_rmq.queue', 'mx_rmq.signal_handler', 'mx_rmq.storage.connection_manager', 'mx_rmq.storage.lua_manager']
IMPORT_CHECK = r"(?<![\w.])(?:mx_rmq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MX_RMQ_HELP = [
    "# mx_rmq - مكتبة mx_rmq للغة APL",
]

_MX_RMQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mx_rmq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MX_RMQ_CONSTS:
        return MX_RMQ_CONSTS[word]
    if word in MX_RMQ_FUNCS:
        return MX_RMQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MX_RMQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MX_RMQ_TOKEN.sub(_mx_rmq_replace, text)
