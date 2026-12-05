"""مولّد تلقائياً — مكتبة python_barbicanclient لـ APL.

مكتبة barbicanclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية barbicanclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_BARBICANCLIENT_FUNCS = {
    "باربيكانكلينت_أساس_أساس_ينتيتي_ماناجير": "barbicanclient.base.BaseEntityManager",
    "باربيكانكلينت_أساس_أساس_ينتيتي_ماناجير_إجمالي": "barbicanclient.base.BaseEntityManager.total",
    "باربيكانكلينت_أساس_سينسوريد_انسخ": "barbicanclient.base.censored_copy",
    "باربيكانكلينت_أساس_صفّي_نول_مفاتيح": "barbicanclient.base.filter_null_keys",
    "باربيكانكلينت_أساس_فاليدات_ريف_اند_ريتورن_ويد": "barbicanclient.base.validate_ref_and_return_uuid",
    "باربيكانكلينت_أساس_كالكولات_ويد_ريف": "barbicanclient.base.calculate_uuid_ref",
    "باربيكانكلينت_أساس_يموتابل_استثناء": "barbicanclient.base.ImmutableException",
    "باربيكانكلينت_باربيكان_باربيكان": "barbicanclient.barbican.Barbican",
    "باربيكانكلينت_باربيكان_باربيكان_إنشاء_كلينت": "barbicanclient.barbican.Barbican.create_client",
    "باربيكانكلينت_باربيكان_باربيكان_إنشاء_كيستون_سيسيون": "barbicanclient.barbican.Barbican.create_keystone_session",
    "باربيكانكلينت_باربيكان_باربيكان_بريبار_إلى_شغّل_كوماند": "barbicanclient.barbican.Barbican.prepare_to_run_command",
    "باربيكانكلينت_باربيكان_باربيكان_بويلد_خيار_بارسير": "barbicanclient.barbican.Barbican.build_option_parser",
    "باربيكانكلينت_باربيكان_باربيكان_بويلد_كوارجس_باسيد_عند_فيرسيون": "barbicanclient.barbican.Barbican.build_kwargs_based_on_version",
    "باربيكانكلينت_باربيكان_باربيكان_تشيك_اوث_ارجومينتس": "barbicanclient.barbican.Barbican.check_auth_arguments",
    "باربيكانكلينت_باربيكان_باربيكان_شغّل": "barbicanclient.barbican.Barbican.run",
    "باربيكانكلينت_باربيكان_باربيكان_كونفيجور_تسجيل": "barbicanclient.barbican.Barbican.configure_logging",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_أضف_ACL_وسيرس": "barbicanclient.barbican_cli.v1.acls.AddACLUsers",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_أضف_ACL_وسيرس_جلب_بارسير": "barbicanclient.barbican_cli.v1.acls.AddACLUsers.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_أضف_ACL_وسيرس_خذ_اكتيون": "barbicanclient.barbican_cli.v1.acls.AddACLUsers.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_احذف_ACL_وسيرس": "barbicanclient.barbican_cli.v1.acls.RemoveACLUsers",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_احذف_ACL_وسيرس_جلب_بارسير": "barbicanclient.barbican_cli.v1.acls.RemoveACLUsers.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_احذف_ACL_وسيرس_خذ_اكتيون": "barbicanclient.barbican_cli.v1.acls.RemoveACLUsers.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_احذف_AC_لس": "barbicanclient.barbican_cli.v1.acls.DeleteACLs",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_احذف_AC_لس_جلب_بارسير": "barbicanclient.barbican_cli.v1.acls.DeleteACLs.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_احذف_AC_لس_خذ_اكتيون": "barbicanclient.barbican_cli.v1.acls.DeleteACLs.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_ارج_ميكسين": "barbicanclient.barbican_cli.v1.acls.ArgMixin",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_ارج_ميكسين_أضف_بير_اكل_ارجس": "barbicanclient.barbican_cli.v1.acls.ArgMixin.add_per_acl_args",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_ارج_ميكسين_أضف_ريف_ارج": "barbicanclient.barbican_cli.v1.acls.ArgMixin.add_ref_arg",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_ارج_ميكسين_إنشاء_اكل_ينتيتي_فروم_ارجس": "barbicanclient.barbican_cli.v1.acls.ArgMixin.create_acl_entity_from_args",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_ارج_ميكسين_إنشاء_بلانك_اكل_ينتيتي_فروم_وري": "barbicanclient.barbican_cli.v1.acls.ArgMixin.create_blank_acl_entity_from_uri",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_ارج_ميكسين_جلب_اكلس_اس_ليستير": "barbicanclient.barbican_cli.v1.acls.ArgMixin.get_acls_as_lister",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_جلب_AC_لس": "barbicanclient.barbican_cli.v1.acls.GetACLs",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_جلب_AC_لس_جلب_بارسير": "barbicanclient.barbican_cli.v1.acls.GetACLs.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_جلب_AC_لس_خذ_اكتيون": "barbicanclient.barbican_cli.v1.acls.GetACLs.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_سوبميت_ACL": "barbicanclient.barbican_cli.v1.acls.SubmitACL",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_سوبميت_ACL_جلب_بارسير": "barbicanclient.barbican_cli.v1.acls.SubmitACL.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_اكلس_سوبميت_ACL_خذ_اكتيون": "barbicanclient.barbican_cli.v1.acls.SubmitACL.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_إنشاء_كونسومير": "barbicanclient.barbican_cli.v1.secrets.CreateConsumer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_إنشاء_كونسومير_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.CreateConsumer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_إنشاء_كونسومير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.CreateConsumer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_احذف_سيكريت": "barbicanclient.barbican_cli.v1.secrets.DeleteSecret",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_احذف_سيكريت_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.DeleteSecret.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_احذف_سيكريت_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.DeleteSecret.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_احذف_كونسومير": "barbicanclient.barbican_cli.v1.secrets.DeleteConsumer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_احذف_كونسومير_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.DeleteConsumer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_احذف_كونسومير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.DeleteConsumer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_جلب_سيكريت": "barbicanclient.barbican_cli.v1.secrets.GetSecret",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_جلب_سيكريت_برودوك_اوتبوت": "barbicanclient.barbican_cli.v1.secrets.GetSecret.produce_output",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_جلب_سيكريت_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.GetSecret.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_جلب_سيكريت_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.GetSecret.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_حدّث_سيكريت": "barbicanclient.barbican_cli.v1.secrets.UpdateSecret",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_حدّث_سيكريت_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.UpdateSecret.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_حدّث_سيكريت_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.UpdateSecret.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_ستور_سيكريت": "barbicanclient.barbican_cli.v1.secrets.StoreSecret",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_ستور_سيكريت_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.StoreSecret.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_ستور_سيكريت_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.StoreSecret.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_قائمة_سيكريت": "barbicanclient.barbican_cli.v1.secrets.ListSecret",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_قائمة_سيكريت_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.ListSecret.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_قائمة_سيكريت_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.ListSecret.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_قائمة_كونسومير": "barbicanclient.barbican_cli.v1.secrets.ListConsumer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_قائمة_كونسومير_جلب_بارسير": "barbicanclient.barbican_cli.v1.secrets.ListConsumer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_سيكريتس_قائمة_كونسومير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.secrets.ListConsumer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كاس_جلب_CA": "barbicanclient.barbican_cli.v1.cas.GetCA",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كاس_جلب_CA_جلب_بارسير": "barbicanclient.barbican_cli.v1.cas.GetCA.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كاس_جلب_CA_خذ_اكتيون": "barbicanclient.barbican_cli.v1.cas.GetCA.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كاس_قائمة_CA": "barbicanclient.barbican_cli.v1.cas.ListCA",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كاس_قائمة_CA_جلب_بارسير": "barbicanclient.barbican_cli.v1.cas.ListCA.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كاس_قائمة_CA_خذ_اكتيون": "barbicanclient.barbican_cli.v1.cas.ListCA.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_إنشاء_كونتينير": "barbicanclient.barbican_cli.v1.containers.CreateContainer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_إنشاء_كونتينير_جلب_بارسير": "barbicanclient.barbican_cli.v1.containers.CreateContainer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_إنشاء_كونتينير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.containers.CreateContainer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_احذف_كونتينير": "barbicanclient.barbican_cli.v1.containers.DeleteContainer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_احذف_كونتينير_جلب_بارسير": "barbicanclient.barbican_cli.v1.containers.DeleteContainer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_احذف_كونتينير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.containers.DeleteContainer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_جلب_كونتينير": "barbicanclient.barbican_cli.v1.containers.GetContainer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_جلب_كونتينير_جلب_بارسير": "barbicanclient.barbican_cli.v1.containers.GetContainer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_جلب_كونتينير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.containers.GetContainer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_قائمة_كونتينير": "barbicanclient.barbican_cli.v1.containers.ListContainer",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_قائمة_كونتينير_جلب_بارسير": "barbicanclient.barbican_cli.v1.containers.ListContainer.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_كونتينيرس_قائمة_كونتينير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.containers.ListContainer.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_إنشاء_وردير": "barbicanclient.barbican_cli.v1.orders.CreateOrder",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_إنشاء_وردير_جلب_بارسير": "barbicanclient.barbican_cli.v1.orders.CreateOrder.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_إنشاء_وردير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.orders.CreateOrder.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_احذف_وردير": "barbicanclient.barbican_cli.v1.orders.DeleteOrder",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_احذف_وردير_جلب_بارسير": "barbicanclient.barbican_cli.v1.orders.DeleteOrder.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_احذف_وردير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.orders.DeleteOrder.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_جلب_وردير": "barbicanclient.barbican_cli.v1.orders.GetOrder",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_جلب_وردير_جلب_بارسير": "barbicanclient.barbican_cli.v1.orders.GetOrder.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_جلب_وردير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.orders.GetOrder.take_action",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_قائمة_وردير": "barbicanclient.barbican_cli.v1.orders.ListOrder",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_قائمة_وردير_جلب_بارسير": "barbicanclient.barbican_cli.v1.orders.ListOrder.get_parser",
    "باربيكانكلينت_باربيكان_كلي_ف_1_ورديرس_قائمة_وردير_خذ_اكتيون": "barbicanclient.barbican_cli.v1.orders.ListOrder.take_action",
    "باربيكانكلينت_باربيكان_مين": "barbicanclient.barbican.main",
    "باربيكانكلينت_ف_1_اكلس_ACL": "barbicanclient.v1.acls.ACL",
    "باربيكانكلينت_ف_1_اكلس_ACL_أضف_وبيراتيون_اكل": "barbicanclient.v1.acls.ACL.add_operation_acl",
    "باربيكانكلينت_ف_1_اكلس_ACL_احذف": "barbicanclient.v1.acls.ACL.remove",
    "باربيكانكلينت_ف_1_اكلس_ACL_جلب": "barbicanclient.v1.acls.ACL.get",
    "باربيكانكلينت_ف_1_اكلس_ACL_جلب_اكل_ريف_فروم_ينتيتي_ريف": "barbicanclient.v1.acls.ACL.get_acl_ref_from_entity_ref",
    "باربيكانكلينت_ف_1_اكلس_ACL_جلب_اكل_ريف_فروم_ينتيتي_ريف_ريلاتيف": "barbicanclient.v1.acls.ACL.get_acl_ref_from_entity_ref_relative",
    "باربيكانكلينت_ف_1_اكلس_ACL_حمّل_اكلس_بيانات": "barbicanclient.v1.acls.ACL.load_acls_data",
    "باربيكانكلينت_ف_1_اكلس_ACL_سوبميت": "barbicanclient.v1.acls.ACL.submit",
    "باربيكانكلينت_ف_1_اكلس_ACL_فاليدات_ينبوت_ريف": "barbicanclient.v1.acls.ACL.validate_input_ref",
    "باربيكانكلينت_ف_1_اكلس_ACL_فورماتير": "barbicanclient.v1.acls.ACLFormatter",
    "باربيكانكلينت_ف_1_اكلس_ACL_ماناجير": "barbicanclient.v1.acls.ACLManager",
    "باربيكانكلينت_ف_1_اكلس_ACL_ماناجير_إنشاء": "barbicanclient.v1.acls.ACLManager.create",
    "باربيكانكلينت_ف_1_اكلس_ACL_ماناجير_جلب": "barbicanclient.v1.acls.ACLManager.get",
    "باربيكانكلينت_ف_1_اكلس_ACL_يدينتيفي_ريف_نوع": "barbicanclient.v1.acls.ACL.identify_ref_type",
    "باربيكانكلينت_ف_1_اكلس_سيكريت_ACL": "barbicanclient.v1.acls.SecretACL",
    "باربيكانكلينت_ف_1_اكلس_كونتينير_ACL": "barbicanclient.v1.acls.ContainerACL",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت": "barbicanclient.v1.secrets.Secret",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_احذف": "barbicanclient.v1.secrets.Secret.delete",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_حدّث": "barbicanclient.v1.secrets.Secret.update",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ستور": "barbicanclient.v1.secrets.Secret.store",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_فورماتير": "barbicanclient.v1.secrets.SecretFormatter",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_كونسوميرس": "barbicanclient.v1.secrets.SecretConsumers",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_كونسوميرس_فورماتير": "barbicanclient.v1.secrets.SecretConsumersFormatter",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير": "barbicanclient.v1.secrets.SecretManager",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_أضف_سيكريت_ميتاداتا": "barbicanclient.v1.secrets.SecretManager.add_secret_metadata",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_إنشاء": "barbicanclient.v1.secrets.SecretManager.create",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_احذف": "barbicanclient.v1.secrets.SecretManager.delete",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_احذف_سيكريت_ميتاداتا": "barbicanclient.v1.secrets.SecretManager.delete_secret_metadata",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_احذف_كونسومير": "barbicanclient.v1.secrets.SecretManager.remove_consumer",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_جلب": "barbicanclient.v1.secrets.SecretManager.get",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_جلب_سيكريت_ميتاداتا": "barbicanclient.v1.secrets.SecretManager.get_secret_metadata",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_حدّث": "barbicanclient.v1.secrets.SecretManager.update",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_ريجيستير_كونسومير": "barbicanclient.v1.secrets.SecretManager.register_consumer",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_ضبط_سيكريت_ميتاداتا": "barbicanclient.v1.secrets.SecretManager.set_secret_metadata",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_قائمة": "barbicanclient.v1.secrets.SecretManager.list",
    "باربيكانكلينت_ف_1_سيكريتس_سيكريت_ماناجير_قائمة_كونسوميرس": "barbicanclient.v1.secrets.SecretManager.list_consumers",
    "باربيكانكلينت_ف_1_سيكريتس_كسول": "barbicanclient.v1.secrets.lazy",
    "باربيكانكلينت_ف_1_سيكريتس_يموتابل_بعد_ساف": "barbicanclient.v1.secrets.immutable_after_save",
    "باربيكانكلينت_ف_1_كاس_CA": "barbicanclient.v1.cas.CA",
    "باربيكانكلينت_ف_1_كاس_CA_فورماتير": "barbicanclient.v1.cas.CAFormatter",
    "باربيكانكلينت_ف_1_كاس_CA_ماناجير": "barbicanclient.v1.cas.CAManager",
    "باربيكانكلينت_ف_1_كاس_CA_ماناجير_جلب": "barbicanclient.v1.cas.CAManager.get",
    "باربيكانكلينت_ف_1_كاس_CA_ماناجير_قائمة": "barbicanclient.v1.cas.CAManager.list",
    "باربيكانكلينت_ف_1_كاس_كسول": "barbicanclient.v1.cas.lazy",
    "باربيكانكلينت_ف_1_كلينت_كلينت": "barbicanclient.v1.client.Client",
    "باربيكانكلينت_ف_1_كونتينيرس_RSA_كونتينير": "barbicanclient.v1.containers.RSAContainer",
    "باربيكانكلينت_ف_1_كونتينيرس_RSA_كونتينير_أضف": "barbicanclient.v1.containers.RSAContainer.add",
    "باربيكانكلينت_ف_1_كونتينيرس_RSA_كونتينير_فورماتير": "barbicanclient.v1.containers.RSAContainerFormatter",
    "باربيكانكلينت_ف_1_كونتينيرس_سيرتيفيكات_كونتينير": "barbicanclient.v1.containers.CertificateContainer",
    "باربيكانكلينت_ف_1_كونتينيرس_سيرتيفيكات_كونتينير_أضف": "barbicanclient.v1.containers.CertificateContainer.add",
    "باربيكانكلينت_ف_1_كونتينيرس_سيرتيفيكات_كونتينير_فورماتير": "barbicanclient.v1.containers.CertificateContainerFormatter",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير": "barbicanclient.v1.containers.Container",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_أضف": "barbicanclient.v1.containers.Container.add",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_احذف": "barbicanclient.v1.containers.Container.delete",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_احذف_2": "barbicanclient.v1.containers.Container.remove",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ستور": "barbicanclient.v1.containers.Container.store",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_فورماتير": "barbicanclient.v1.containers.ContainerFormatter",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير": "barbicanclient.v1.containers.ContainerManager",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_إنشاء": "barbicanclient.v1.containers.ContainerManager.create",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_إنشاء_رسا": "barbicanclient.v1.containers.ContainerManager.create_rsa",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_إنشاء_سيرتيفيكات": "barbicanclient.v1.containers.ContainerManager.create_certificate",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_احذف": "barbicanclient.v1.containers.ContainerManager.delete",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_احذف_كونسومير": "barbicanclient.v1.containers.ContainerManager.remove_consumer",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_جلب": "barbicanclient.v1.containers.ContainerManager.get",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_ريجيستير_كونسومير": "barbicanclient.v1.containers.ContainerManager.register_consumer",
    "باربيكانكلينت_ف_1_كونتينيرس_كونتينير_ماناجير_قائمة": "barbicanclient.v1.containers.ContainerManager.list",
    "باربيكانكلينت_ف_1_ورديرس_اسيميتريك_وردير": "barbicanclient.v1.orders.AsymmetricOrder",
    "باربيكانكلينت_ف_1_ورديرس_اسيميتريك_وردير_فورماتير": "barbicanclient.v1.orders.AsymmetricOrderFormatter",
    "باربيكانكلينت_ف_1_ورديرس_مفتاح_وردير": "barbicanclient.v1.orders.KeyOrder",
    "باربيكانكلينت_ف_1_ورديرس_مفتاح_وردير_فورماتير": "barbicanclient.v1.orders.KeyOrderFormatter",
    "باربيكانكلينت_ف_1_ورديرس_وردير": "barbicanclient.v1.orders.Order",
    "باربيكانكلينت_ف_1_ورديرس_وردير_احذف": "barbicanclient.v1.orders.Order.delete",
    "باربيكانكلينت_ف_1_ورديرس_وردير_سوبميت": "barbicanclient.v1.orders.Order.submit",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير": "barbicanclient.v1.orders.OrderManager",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير_إنشاء": "barbicanclient.v1.orders.OrderManager.create",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير_إنشاء_اسيميتريك": "barbicanclient.v1.orders.OrderManager.create_asymmetric",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير_إنشاء_مفتاح": "barbicanclient.v1.orders.OrderManager.create_key",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير_احذف": "barbicanclient.v1.orders.OrderManager.delete",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير_جلب": "barbicanclient.v1.orders.OrderManager.get",
    "باربيكانكلينت_ف_1_ورديرس_وردير_ماناجير_قائمة": "barbicanclient.v1.orders.OrderManager.list",
    "باربيكانكلينت_ف_1_ورديرس_يموتابل_بعد_ساف": "barbicanclient.v1.orders.immutable_after_save",
    "باربيكانكلينت_فورماتير_ينتيتي_فورماتير": "barbicanclient.formatter.EntityFormatter",
    "باربيكانكلينت_فورماتير_ينتيتي_فورماتير_إلى_قاموس": "barbicanclient.formatter.EntityFormatter.to_dict",
    "باربيكانكلينت_كلينت_كلينت": "barbicanclient.client.Client",
    "باربيكانكلينت_كلينت_ينف": "barbicanclient.client.env",
    "باربيكانكلينت_وسك_بلوجين_بويلد_خيار_بارسير": "barbicanclient.osc_plugin.build_option_parser",
    "باربيكانكلينت_وسك_بلوجين_ماك_كلينت": "barbicanclient.osc_plugin.make_client",
    "باربيكانكلينت_يكسيبتيونس_HTTP_اوث_خطأ": "barbicanclient.exceptions.HTTPAuthError",
    "باربيكانكلينت_يكسيبتيونس_HTTP_خطأ": "barbicanclient.exceptions.HTTPError",
    "باربيكانكلينت_يكسيبتيونس_HTTP_سيرفير_خطأ": "barbicanclient.exceptions.HTTPServerError",
    "باربيكانكلينت_يكسيبتيونس_HTTP_كلينت_خطأ": "barbicanclient.exceptions.HTTPClientError",
    "باربيكانكلينت_يكسيبتيونس_باربيكان_استثناء": "barbicanclient.exceptions.BarbicanException",
    "باربيكانكلينت_يكسيبتيونس_بيلود_استثناء": "barbicanclient.exceptions.PayloadException",
    "باربيكانكلينت_يكسيبتيونس_سيكريت_يملك_كونسوميرس": "barbicanclient.exceptions.SecretHasConsumers",
    "باربيكانكلينت_يكسيبتيونس_ونسوبورتيد_فيرسيون": "barbicanclient.exceptions.UnsupportedVersion",
}

PYTHON_BARBICANCLIENT_CONSTS = {
    "باربيكانكلينت_باربيكان_باربيكان_DEBUG_LEVEL": "barbicanclient.barbican.Barbican.DEBUG_LEVEL",
    "باربيكانكلينت_باربيكان_باربيكان_DEBUG_ميساج_فورمات": "barbicanclient.barbican.Barbican.DEBUG_MESSAGE_FORMAT",
    "باربيكانكلينت_باربيكان_باربيكان_INFO_LEVEL": "barbicanclient.barbican.Barbican.INFO_LEVEL",
    "باربيكانكلينت_باربيكان_باربيكان_كونسول_ميساج_فورمات": "barbicanclient.barbican.Barbican.CONSOLE_MESSAGE_FORMAT",
    "باربيكانكلينت_باربيكان_باربيكان_وارنينج_LEVEL": "barbicanclient.barbican.Barbican.WARNING_LEVEL",
    "باربيكانكلينت_ف_1_اكلس_افتراضي_وبيراتيون_TYPE": "barbicanclient.v1.acls.DEFAULT_OPERATION_TYPE",
    "باربيكانكلينت_وسك_بلوجين_API_NAME": "barbicanclient.osc_plugin.API_NAME",
    "باربيكانكلينت_وسك_بلوجين_API_فيرسيون_خيار": "barbicanclient.osc_plugin.API_VERSION_OPTION",
    "باربيكانكلينت_وسك_بلوجين_افتراضي_API_فيرسيون": "barbicanclient.osc_plugin.DEFAULT_API_VERSION",
}

IMPORT_MODULES = ['barbicanclient', 'barbicanclient.barbican', 'barbicanclient.barbican_cli.v1.acls', 'barbicanclient.barbican_cli.v1.cas', 'barbicanclient.barbican_cli.v1.containers', 'barbicanclient.barbican_cli.v1.orders', 'barbicanclient.barbican_cli.v1.secrets', 'barbicanclient.base', 'barbicanclient.client', 'barbicanclient.exceptions', 'barbicanclient.formatter', 'barbicanclient.osc_plugin', 'barbicanclient.v1.acls', 'barbicanclient.v1.cas', 'barbicanclient.v1.client', 'barbicanclient.v1.containers', 'barbicanclient.v1.orders', 'barbicanclient.v1.secrets']
IMPORT_CHECK = r"(?<![\w.])(?:barbicanclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_BARBICANCLIENT_HELP = [
    "# python_barbicanclient - مكتبة barbicanclient للغة APL",
]

_PYTHON_BARBICANCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_barbicanclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_BARBICANCLIENT_CONSTS:
        return PYTHON_BARBICANCLIENT_CONSTS[word]
    if word in PYTHON_BARBICANCLIENT_FUNCS:
        return PYTHON_BARBICANCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_BARBICANCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_BARBICANCLIENT_TOKEN.sub(_python_barbicanclient_replace, text)
