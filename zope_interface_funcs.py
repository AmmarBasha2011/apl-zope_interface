"""مولّد تلقائياً — مكتبة zope_interface لـ APL.

واجهات زوب.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zope.interface، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZOPE_INTERFACE_FUNCS = {
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري": "zope.interface.adapter.BaseAdapterRegistry",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_تشانجيد": "zope.interface.adapter.BaseAdapterRegistry.changed",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_جلب": "zope.interface.adapter.BaseAdapterRegistry.get",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_ريبويلد": "zope.interface.adapter.BaseAdapterRegistry.rebuild",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_ريجيستير": "zope.interface.adapter.BaseAdapterRegistry.register",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_ريجيستيريد": "zope.interface.adapter.BaseAdapterRegistry.registered",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_سوبسكريب": "zope.interface.adapter.BaseAdapterRegistry.subscribe",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_سوبسكريبيد": "zope.interface.adapter.BaseAdapterRegistry.subscribed",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_كل_ريجيستراتيونس": "zope.interface.adapter.BaseAdapterRegistry.allRegistrations",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_كل_سوبسكريبتيونس": "zope.interface.adapter.BaseAdapterRegistry.allSubscriptions",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_ونريجيستير": "zope.interface.adapter.BaseAdapterRegistry.unregister",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_أساس_ادابتير_ريجيستري_ونسوبسكريب": "zope.interface.adapter.BaseAdapterRegistry.unsubscribe",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_ريجيستري": "zope.interface.adapter.AdapterRegistry",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_ريجيستري_تشانجيد": "zope.interface.adapter.AdapterRegistry.changed",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب": "zope.interface.adapter.AdapterLookup",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس": "zope.interface.adapter.AdapterLookupBase",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_أضف_يكستيندور": "zope.interface.adapter.AdapterLookupBase.add_extendor",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_احذف_يكستيندور": "zope.interface.adapter.AdapterLookupBase.remove_extendor",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_تشانجيد": "zope.interface.adapter.AdapterLookupBase.changed",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_سوبسكريبيرس": "zope.interface.adapter.AdapterLookupBase.subscribers",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_كويري_مولتي_ادابتير": "zope.interface.adapter.AdapterLookupBase.queryMultiAdapter",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_ناميس": "zope.interface.adapter.AdapterLookupBase.names",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_ادابتير_لوكوب_أساس_ينيت_يكستيندورس": "zope.interface.adapter.AdapterLookupBase.init_extendors",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_فيريفينج_ادابتير_ريجيستري": "zope.interface.adapter.VerifyingAdapterRegistry",
    "زوب_إنترفيس_ينتيرفاك_ادابتير_فيريفينج_ادابتير_لوكوب": "zope.interface.adapter.VerifyingAdapterLookup",
    "زوب_إنترفيس_ينتيرفاك_ادفيك_جلب_فرام_معلومات": "zope.interface.advice.getFrameInfo",
    "زوب_إنترفيس_ينتيرفاك_ادفيك_ديتيرمين_ميتاكلاس": "zope.interface.advice.determineMetaclass",
    "زوب_إنترفيس_ينتيرفاك_ادفيك_مينيمال_باسيس": "zope.interface.advice.minimalBases",
    "زوب_إنترفيس_ينتيرفاك_ادفيك_يس_كلاس_ادفيسور": "zope.interface.advice.isClassAdvisor",
    "زوب_إنترفيس_ينتيرفاك_دوكومينت_اس_ري_ستروكتوريد_نص": "zope.interface.document.asReStructuredText",
    "زوب_إنترفيس_ينتيرفاك_دوكومينت_اس_ستروكتوريد_نص": "zope.interface.document.asStructuredText",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_السو_بروفيديس": "zope.interface.declarations.alsoProvides",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_بروفيدير": "zope.interface.declarations.provider",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_بروفيديس": "zope.interface.declarations.Provides",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_ديريكتلي_بروفيديد_حسب": "zope.interface.declarations.directlyProvidedBy",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_ديريكتلي_بروفيديس": "zope.interface.declarations.directlyProvides",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_ديكلاراتيون": "zope.interface.declarations.Declaration",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_ديكلاراتيون_فلاتينيد": "zope.interface.declarations.Declaration.flattened",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_كلاس_بروفيديس": "zope.interface.declarations.ClassProvides",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_كلاس_يمبليمينتس": "zope.interface.declarations.classImplements",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_كلاس_يمبليمينتس_أول": "zope.interface.declarations.classImplementsFirst",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_كلاس_يمبليمينتس_فقط": "zope.interface.declarations.classImplementsOnly",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_مودول_بروفيديس": "zope.interface.declarations.moduleProvides",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_ناميد": "zope.interface.declarations.named",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_نو_لونجير_بروفيديس": "zope.interface.declarations.noLongerProvides",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_وبجيكت_سبيسيفيكاتيون": "zope.interface.declarations.ObjectSpecification",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_يمبليمينتس": "zope.interface.declarations.Implements",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_يمبليمينتس_تشانجيد": "zope.interface.declarations.Implements.changed",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_يمبليمينتس_ناميد": "zope.interface.declarations.Implements.named",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_يمبليمينتير": "zope.interface.declarations.implementer",
    "زوب_إنترفيس_ينتيرفاك_ديكلاراتيونس_يمبليمينتير_فقط": "zope.interface.declarations.implementer_only",
    "زوب_إنترفيس_ينتيرفاك_رو_C3": "zope.interface.ro.C3",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_ORIG_LOG_تشانجيد_IRO": "zope.interface.ro.C3.ORIG_LOG_CHANGED_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_ORIG_TRACK_BAD_IRO": "zope.interface.ro.C3.ORIG_TRACK_BAD_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_ORIG_USE_ليجاسي_IRO": "zope.interface.ro.C3.ORIG_USE_LEGACY_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_ORIG_صارم_IRO": "zope.interface.ro.C3.ORIG_STRICT_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_WARN_BAD_IRO": "zope.interface.ro.C3.WARN_BAD_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_ريسولفير": "zope.interface.ro.C3.resolver",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_مرو": "zope.interface.ro.C3.mro",
    "زوب_إنترفيس_ينتيرفاك_رو_رو": "zope.interface.ro.ro",
    "زوب_إنترفيس_ينتيرفاك_رو_يس_كونسيستينت": "zope.interface.ro.is_consistent",
    "زوب_إنترفيس_ينتيرفاك_رو_ينكونسيستينت_ريسولوتيون_وردير_خطأ": "zope.interface.ro.InconsistentResolutionOrderError",
    "زوب_إنترفيس_ينتيرفاك_رو_ينكونسيستينت_ريسولوتيون_وردير_وارنينج": "zope.interface.ro.InconsistentResolutionOrderWarning",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_ادابتير_ريجيستراتيون": "zope.interface.registry.AdapterRegistration",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_سوبسكريبتيون_ريجيستراتيون": "zope.interface.registry.SubscriptionRegistration",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس": "zope.interface.registry.Components",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_جلب_ادابتير": "zope.interface.registry.Components.getAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_جلب_ادابتيرس": "zope.interface.registry.Components.getAdapters",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_جلب_كل_وتيليتيس_ريجيستيريد_فور": "zope.interface.registry.Components.getAllUtilitiesRegisteredFor",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_جلب_مولتي_ادابتير": "zope.interface.registry.Components.getMultiAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_جلب_وتيليتي": "zope.interface.registry.Components.getUtility",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_جلب_وتيليتيس_فور": "zope.interface.registry.Components.getUtilitiesFor",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريبويلد_وتيليتي_ريجيستري_فروم_لوكال_ذاكرة_مؤقتة": "zope.interface.registry.Components.rebuildUtilityRegistryFromLocalCache",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستير_ادابتير": "zope.interface.registry.Components.registerAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستير_سوبسكريبتيون_ادابتير": "zope.interface.registry.Components.registerSubscriptionAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستير_هاندلير": "zope.interface.registry.Components.registerHandler",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستير_وتيليتي": "zope.interface.registry.Components.registerUtility",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستيريد_ادابتيرس": "zope.interface.registry.Components.registeredAdapters",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستيريد_سوبسكريبتيون_ادابتيرس": "zope.interface.registry.Components.registeredSubscriptionAdapters",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستيريد_هاندليرس": "zope.interface.registry.Components.registeredHandlers",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ريجيستيريد_وتيليتيس": "zope.interface.registry.Components.registeredUtilities",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_سوبسكريبيرس": "zope.interface.registry.Components.subscribers",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_كويري_ادابتير": "zope.interface.registry.Components.queryAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_كويري_مولتي_ادابتير": "zope.interface.registry.Components.queryMultiAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_كويري_وتيليتي": "zope.interface.registry.Components.queryUtility",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_هاندل": "zope.interface.registry.Components.handle",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ونريجيستير_ادابتير": "zope.interface.registry.Components.unregisterAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ونريجيستير_سوبسكريبتيون_ادابتير": "zope.interface.registry.Components.unregisterSubscriptionAdapter",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ونريجيستير_هاندلير": "zope.interface.registry.Components.unregisterHandler",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_كومبونينتس_ونريجيستير_وتيليتي": "zope.interface.registry.Components.unregisterUtility",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_نوتيفي": "zope.interface.registry.notify",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_هاندلير_ريجيستراتيون": "zope.interface.registry.HandlerRegistration",
    "زوب_إنترفيس_ينتيرفاك_ريجيستري_وتيليتي_ريجيستراتيون": "zope.interface.registry.UtilityRegistration",
    "زوب_إنترفيس_ينتيرفاك_فيريفي_فيريفي_كلاس": "zope.interface.verify.verifyClass",
    "زوب_إنترفيس_ينتيرفاك_فيريفي_فيريفي_وبجيكت": "zope.interface.verify.verifyObject",
    "زوب_إنترفيس_ينتيرفاك_كومون_ABC_ينتيرفاك_كلاس": "zope.interface.common.ABCInterfaceClass",
    "زوب_إنترفيس_ينتيرفاك_كومون_ABC_ينتيرفاك_كلاس_جلب_ABC": "zope.interface.common.ABCInterfaceClass.getABC",
    "زوب_إنترفيس_ينتيرفاك_كومون_ABC_ينتيرفاك_كلاس_جلب_ريجيستيريد_كونفورميرس": "zope.interface.common.ABCInterfaceClass.getRegisteredConformers",
    "زوب_إنترفيس_ينتيرفاك_كومون_وبتيونال": "zope.interface.common.optional",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_باد_يمبليمينتس": "zope.interface.exceptions.BadImplements",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_بروكين_ميثود_يمبليمينتاتيون": "zope.interface.exceptions.BrokenMethodImplementation",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_بروكين_يمبليمينتاتيون": "zope.interface.exceptions.BrokenImplementation",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_دويس_نوت_يمبليمينت": "zope.interface.exceptions.DoesNotImplement",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_مولتيبل_ينفاليد": "zope.interface.exceptions.MultipleInvalid",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_ينفاليد": "zope.interface.exceptions.Invalid",
    "زوب_إنترفيس_ينتيرفاك_يكسيبتيونس_ينفاليد_ينتيرفاك": "zope.interface.exceptions.InvalidInterface",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاسيس_ريجيستراتيون_يفينت": "zope.interface.interfaces.RegistrationEvent",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاسيس_ريجيستيريد": "zope.interface.interfaces.Registered",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاسيس_كومبونينت_لوكوب_خطأ": "zope.interface.interfaces.ComponentLookupError",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاسيس_وبجيكت_يفينت": "zope.interface.interfaces.ObjectEvent",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاسيس_ونريجيستيريد": "zope.interface.interfaces.Unregistered",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاسيس_ينفاليد": "zope.interface.interfaces.Invalid",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_اتريبوت": "zope.interface.interface.Attribute",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_اسم_اند_مودول_كومباريسون_ميكسين": "zope.interface.interface.NameAndModuleComparisonMixin",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_تاجيد_قيمة": "zope.interface.interface.taggedValue",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون": "zope.interface.interface.Specification",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_بروفيديد_حسب": "zope.interface.interface.Specification.providedBy",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_تشانجيد": "zope.interface.interface.Specification.changed",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_جلب": "zope.interface.interface.Specification.get",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_سوبسكريب": "zope.interface.interface.Specification.subscribe",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_ونسوبسكريب": "zope.interface.interface.Specification.unsubscribe",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_ويكريف": "zope.interface.interface.Specification.weakref",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_يس_ور_يكستيندس": "zope.interface.interface.Specification.isOrExtends",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_يكستيندس": "zope.interface.interface.Specification.extends",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_سبيسيفيكاتيون_ينتيرفاسيس": "zope.interface.interface.Specification.interfaces",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_فروم_فونكتيون": "zope.interface.interface.fromFunction",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_فروم_ميثود": "zope.interface.interface.fromMethod",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ميثود": "zope.interface.interface.Method",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ميثود_جلب_سيجناتور_معلومات": "zope.interface.interface.Method.getSignatureInfo",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ميثود_جلب_سيجناتور_نص": "zope.interface.interface.Method.getSignatureString",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت": "zope.interface.interface.Element",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت_جلب_اسم": "zope.interface.interface.Element.getName",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت_جلب_دوك": "zope.interface.interface.Element.getDoc",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت_جلب_ديريكت_تاجيد_قيمة": "zope.interface.interface.Element.getDirectTaggedValue",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت_جلب_ديريكت_تاجيد_قيمة_تاجس": "zope.interface.interface.Element.getDirectTaggedValueTags",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت_ضبط_تاجيد_قيمة": "zope.interface.interface.Element.setTaggedValue",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_يليمينت_كويري_ديريكت_تاجيد_قيمة": "zope.interface.interface.Element.queryDirectTaggedValue",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاسيميثود": "zope.interface.interface.interfacemethod",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس": "zope.interface.interface.InterfaceClass",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_جلب_باسيس": "zope.interface.interface.InterfaceClass.getBases",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_جلب_تاجيد_قيمة": "zope.interface.interface.InterfaceClass.getTaggedValue",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_جلب_تاجيد_قيمة_تاجس": "zope.interface.interface.InterfaceClass.getTaggedValueTags",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_جلب_ديسكريبتيون_فور": "zope.interface.interface.InterfaceClass.getDescriptionFor",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_ديريكت": "zope.interface.interface.InterfaceClass.direct",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_فاليدات_ينفاريانتس": "zope.interface.interface.InterfaceClass.validateInvariants",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_كويري_تاجيد_قيمة": "zope.interface.interface.InterfaceClass.queryTaggedValue",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_كويري_ديسكريبتيون_فور": "zope.interface.interface.InterfaceClass.queryDescriptionFor",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_ناميس": "zope.interface.interface.InterfaceClass.names",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_ناميس_اند_ديسكريبتيونس": "zope.interface.interface.InterfaceClass.namesAndDescriptions",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_يس_يكوال_ور_يكستينديد_حسب": "zope.interface.interface.InterfaceClass.isEqualOrExtendedBy",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_كلاس_ينتيرفاسيس": "zope.interface.interface.InterfaceClass.interfaces",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينفاريانت": "zope.interface.interface.invariant",
}

ZOPE_INTERFACE_CONSTS = {
    "زوب_إنترفيس_ينتيرفاك_رو_C3_LOG_تشانجيد_IRO": "zope.interface.ro.C3.LOG_CHANGED_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_TRACK_BAD_IRO": "zope.interface.ro.C3.TRACK_BAD_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_USE_ليجاسي_IRO": "zope.interface.ro.C3.USE_LEGACY_IRO",
    "زوب_إنترفيس_ينتيرفاك_رو_C3_صارم_IRO": "zope.interface.ro.C3.STRICT_IRO",
    "زوب_إنترفيس_ينتيرفاك_كومون_بويلتينس_PY313_OR_OLDER": "zope.interface.common.builtins.PY313_OR_OLDER",
    "زوب_إنترفيس_ينتيرفاك_كومون_كوليكتيونس_PY313_OR_OLDER": "zope.interface.common.collections.PY313_OR_OLDER",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_CO_فارارجس": "zope.interface.interface.CO_VARARGS",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_CO_فاركيوردس": "zope.interface.interface.CO_VARKEYWORDS",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_تاجيد_DATA": "zope.interface.interface.TAGGED_DATA",
    "زوب_إنترفيس_ينتيرفاك_ينتيرفاك_ينتيرفاك_ميثودس": "zope.interface.interface.INTERFACE_METHODS",
}

IMPORT_MODULES = ['zope.interface', 'zope.interface.adapter', 'zope.interface.advice', 'zope.interface.common', 'zope.interface.common.builtins', 'zope.interface.common.collections', 'zope.interface.declarations', 'zope.interface.document', 'zope.interface.exceptions', 'zope.interface.interface', 'zope.interface.interfaces', 'zope.interface.registry', 'zope.interface.ro', 'zope.interface.verify']
IMPORT_CHECK = r"(?<![\w.])(?:zope.interface)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZOPE_INTERFACE_HELP = [
    "# zope_interface - واجهات زوب",
]

_ZOPE_INTERFACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zope_interface_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZOPE_INTERFACE_CONSTS:
        return ZOPE_INTERFACE_CONSTS[word]
    if word in ZOPE_INTERFACE_FUNCS:
        return ZOPE_INTERFACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZOPE_INTERFACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZOPE_INTERFACE_TOKEN.sub(_zope_interface_replace, text)
