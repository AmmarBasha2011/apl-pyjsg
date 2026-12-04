"""مولّد تلقائياً — مكتبة pyjsg لـ APL.

مكتبة pyjsg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjsg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJSG_FUNCS = {
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير": "pyjsg.parser.jsgParserParser.jsgParserParser",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_اري_ديف": "pyjsg.parser.jsgParserParser.jsgParserParser.arrayDef",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_اري_يكسبر": "pyjsg.parser.jsgParserParser.jsgParserParser.arrayExpr",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_بارتيكل": "pyjsg.parser.jsgParserParser.jsgParserParser.particle",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_بارتيكل_وبت": "pyjsg.parser.jsgParserParser.jsgParserParser.particleOpt",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_بروبيرتي_نوع": "pyjsg.parser.jsgParserParser.jsgParserParser.propertyType",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_بروبيرتي_ور_جمّع": "pyjsg.parser.jsgParserParser.jsgParserParser.propertyOrGroup",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_بروبيرتي_ور_جمّع_قائمة": "pyjsg.parser.jsgParserParser.jsgParserParser.propertyOrGroupList",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_تيرمينال": "pyjsg.parser.jsgParserParser.jsgParserParser.terminal",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_جرامار_يلت": "pyjsg.parser.jsgParserParser.jsgParserParser.grammarElt",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_دوك": "pyjsg.parser.jsgParserParser.jsgParserParser.doc",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ديريكتيف": "pyjsg.parser.jsgParserParser.jsgParserParser.directive",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_اتوم": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerAtom",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_الت": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerAlt",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_الت_قائمة": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerAltList",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_الياس": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerAlias",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_الياس_ديف": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerAliasDef",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_بلوك": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerBlock",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_رول_بلوك": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerRuleBlock",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_رول_سبيك": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerRuleSpec",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_يليمينت": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerElement",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ليكسير_يليمينتس": "pyjsg.parser.jsgParserParser.jsgParserParser.lexerElements",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_نوع_التيرناتيفيس": "pyjsg.parser.jsgParserParser.jsgParserParser.typeAlternatives",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_نوع_يكسيبتيونس": "pyjsg.parser.jsgParserParser.jsgParserParser.typeExceptions",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_وبجيكت_الياس": "pyjsg.parser.jsgParserParser.jsgParserParser.objectAlias",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_وبجيكت_ديف": "pyjsg.parser.jsgParserParser.jsgParserParser.objectDef",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_وبجيكت_يكسبر": "pyjsg.parser.jsgParserParser.jsgParserParser.objectExpr",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_وبجيكت_يكسبر_ديف": "pyjsg.parser.jsgParserParser.jsgParserParser.objectExprDef",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_يبنف_سوفيكس": "pyjsg.parser.jsgParserParser.jsgParserParser.ebnfSuffix",
    "بيجسج_بارسير_جسج_بارسير_بارسير_سيرياليزيد_ATN": "pyjsg.parser.jsgParserParser.serializedATN",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير": "pyjsg.parser.jsgParserLexer.jsgParserLexer",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_سيرياليزيد_ATN": "pyjsg.parser.jsgParserLexer.serializedATN",
    "بيجسج_بارسير_يمبل_انونيماوسيدينتيفيرفاكتوري_انونيماوس_يدينتيفير_فاكتوري": "pyjsg.parser_impl.anonymousidentifierfactory.AnonymousIdentifierFactory",
    "بيجسج_بارسير_يمبل_انونيماوسيدينتيفيرفاكتوري_انونيماوس_يدينتيفير_فاكتوري_التالي_يد": "pyjsg.parser_impl.anonymousidentifierfactory.AnonymousIdentifierFactory.next_id",
    "بيجسج_بارسير_يمبل_انونيماوسيدينتيفيرفاكتوري_انونيماوس_يدينتيفير_فاكتوري_هل_انون": "pyjsg.parser_impl.anonymousidentifierfactory.AnonymousIdentifierFactory.is_anon",
    "بيجسج_جسجليب_تيبينج_باتش_37_اتحاد_كونفورمس": "pyjsg.jsglib.typing_patch_37.union_conforms",
    "بيجسج_جسجليب_تيبينج_باتش_37_بروك_فوروارد": "pyjsg.jsglib.typing_patch_37.proc_forward",
    "بيجسج_جسجليب_تيبينج_باتش_37_هل_اتحاد": "pyjsg.jsglib.typing_patch_37.is_union",
    "بيجسج_جسجليب_تيبينج_باتش_37_هل_قاموس": "pyjsg.jsglib.typing_patch_37.is_dict",
    "بيجسج_جسجليب_تيبينج_باتش_37_هل_يتيرابل": "pyjsg.jsglib.typing_patch_37.is_iterable",
    "بيجسج_جسجليب_جسج_اري_JSG_اري": "pyjsg.jsglib.jsg_array.JSGArray",
    "بيجسج_جسجليب_جسج_اري_اري_غلاف": "pyjsg.jsglib.jsg_array.ArrayWrapper",
    "بيجسج_جسجليب_جسج_اري_اري_غلاف_ميتا": "pyjsg.jsglib.jsg_array.ArrayWrapperMeta",
    "بيجسج_جسجليب_جسج_اري_اري_فاكتوري": "pyjsg.jsglib.jsg_array.ArrayFactory",
    "بيجسج_جسجليب_جسج_انيتيب_أي_نوع": "pyjsg.jsglib.jsg_anytype.AnyType",
    "بيجسج_جسجليب_جسج_انيتيب_أي_نوع_غلاف": "pyjsg.jsglib.jsg_anytype.AnyTypeWrapper",
    "بيجسج_جسجليب_جسج_انيتيب_أي_نوع_غلاف_ميتا": "pyjsg.jsglib.jsg_anytype.AnyTypeWrapperMeta",
    "بيجسج_جسجليب_جسج_انيتيب_أي_نوع_فاكتوري": "pyjsg.jsglib.jsg_anytype.AnyTypeFactory",
    "بيجسج_جسجليب_جسج_انيتيب_أي_نوع_ميتا": "pyjsg.jsglib.jsg_anytype.AnyTypeMeta",
    "بيجسج_جسجليب_جسج_سترينجس_JSG_باتيرن": "pyjsg.jsglib.jsg_strings.JSGPattern",
    "بيجسج_جسجليب_جسج_سترينجس_JSG_باتيرن_مطابقات": "pyjsg.jsglib.jsg_strings.JSGPattern.matches",
    "بيجسج_جسجليب_جسج_سترينجس_JSG_باتيرنيد": "pyjsg.jsglib.jsg_strings.JSGPatterned",
    "بيجسج_جسجليب_جسج_سترينجس_JSG_باتيرنيد_فال_ميتا": "pyjsg.jsglib.jsg_strings.JSGPatternedValMeta",
    "بيجسج_جسجليب_جسج_سترينجس_JSG_نص": "pyjsg.jsglib.jsg_strings.JSGString",
    "بيجسج_جسجليب_جسج_سترينجس_بولين": "pyjsg.jsglib.jsg_strings.Boolean",
    "بيجسج_جسجليب_جسج_سترينجس_رقم": "pyjsg.jsglib.jsg_strings.Number",
    "بيجسج_جسجليب_جسج_سترينجس_نص": "pyjsg.jsglib.jsg_strings.String",
    "بيجسج_جسجليب_جسج_سترينجس_ينتيجير": "pyjsg.jsglib.jsg_strings.Integer",
    "بيجسج_جسجليب_جسج_فاليداتيبل_JSG_فاليداتيبل": "pyjsg.jsglib.jsg_validateable.JSGValidateable",
    "بيجسج_جسجليب_جسج_كونتيكست_JSG_كونتيكست": "pyjsg.jsglib.jsg_context.JSGContext",
    "بيجسج_جسجليب_جسج_كونتيكست_JSG_كونتيكست_ونفاليداتيد_بارم": "pyjsg.jsglib.jsg_context.JSGContext.unvalidated_parm",
    "بيجسج_جسجليب_جسج_نول_JSG_نول": "pyjsg.jsglib.jsg_null.JSGNull",
    "بيجسج_جسجليب_جسج_نول_JSG_نول_ميتا": "pyjsg.jsglib.jsg_null.JSGNullMeta",
    "بيجسج_جسجليب_جسج_وبجيكت_JSG_وبجيكت": "pyjsg.jsglib.jsg_object.JSGObject",
    "بيجسج_جسجليب_جسج_وبجيكت_JSG_وبجيكت_ميتا": "pyjsg.jsglib.jsg_object.JSGObjectMeta",
    "بيجسج_جسجليب_جسج_وبجيكت_وبجيكت": "pyjsg.jsglib.jsg_object.Object",
    "بيجسج_جسجليب_جسج_وبجيكت_وبجيكت_غلاف": "pyjsg.jsglib.jsg_object.ObjectWrapper",
    "بيجسج_جسجليب_جسج_وبجيكت_وبجيكت_غلاف_ميتا": "pyjsg.jsglib.jsg_object.ObjectWrapperMeta",
    "بيجسج_جسجليب_جسج_وبجيكت_وبجيكت_فاكتوري": "pyjsg.jsglib.jsg_object.ObjectFactory",
    "بيجسج_جسجليب_جسج_وبجيكتماب_JSG_وبجيكت_طبّق": "pyjsg.jsglib.jsg_objectmap.JSGObjectMap",
    "بيجسج_جسجليب_كونفورمانك_كونفورمس": "pyjsg.jsglib.conformance.conforms",
    "بيجسج_جسجليب_كونفورمانك_يليمينت_كونفورمس": "pyjsg.jsglib.conformance.element_conforms",
    "بيجسج_جسجليب_لوجير_لوجير": "pyjsg.jsglib.logger.Logger",
    "بيجسج_جسجليب_لوجير_لوجير_2": "pyjsg.jsglib.logger.logger",
    "بيجسج_جسجليب_لوجير_لوجير_جسون_ريبر": "pyjsg.jsglib.logger.Logger.json_repr",
    "بيجسج_جسجليب_لوجير_لوجير_جيتفالوي": "pyjsg.jsglib.logger.Logger.getvalue",
    "بيجسج_جسجليب_لوجير_لوجير_سجل": "pyjsg.jsglib.logger.Logger.log",
    "بيجسج_جسجليب_لودير_حمّل": "pyjsg.jsglib.loader.load",
    "بيجسج_جسجليب_لودير_لودس": "pyjsg.jsglib.loader.loads",
    "بيجسج_جسجليب_لودير_لودس_لودير": "pyjsg.jsglib.loader.loads_loader",
    "بيجسج_جسجليب_لودير_هل_فاليد": "pyjsg.jsglib.loader.is_valid",
    "بيجسج_جسجليب_لودير_يسينستانك": "pyjsg.jsglib.loader.isinstance_",
    "بيجسج_جسجليب_يمبتي_يمبتي": "pyjsg.jsglib.empty.Empty",
}

PYJSG_CONSTS = {
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ANY": "pyjsg.parser.jsgParserParser.jsgParserParser.ANY",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_EOF": "pyjsg.parser.jsgParserParser.jsgParserParser.EOF",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_ID": "pyjsg.parser.jsgParserParser.jsgParserParser.ID",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_INT": "pyjsg.parser.jsgParserParser.jsgParserParser.INT",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_LEXER_CHAR_SET": "pyjsg.parser.jsgParserParser.jsgParserParser.LEXER_CHAR_SET",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_LEXER_ID": "pyjsg.parser.jsgParserParser.jsgParserParser.LEXER_ID",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_PASS": "pyjsg.parser.jsgParserParser.jsgParserParser.PASS",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_0": "pyjsg.parser.jsgParserParser.jsgParserParser.T__0",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_1": "pyjsg.parser.jsgParserParser.jsgParserParser.T__1",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_10": "pyjsg.parser.jsgParserParser.jsgParserParser.T__10",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_11": "pyjsg.parser.jsgParserParser.jsgParserParser.T__11",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_12": "pyjsg.parser.jsgParserParser.jsgParserParser.T__12",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_13": "pyjsg.parser.jsgParserParser.jsgParserParser.T__13",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_14": "pyjsg.parser.jsgParserParser.jsgParserParser.T__14",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_15": "pyjsg.parser.jsgParserParser.jsgParserParser.T__15",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_16": "pyjsg.parser.jsgParserParser.jsgParserParser.T__16",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_17": "pyjsg.parser.jsgParserParser.jsgParserParser.T__17",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_18": "pyjsg.parser.jsgParserParser.jsgParserParser.T__18",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_2": "pyjsg.parser.jsgParserParser.jsgParserParser.T__2",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_3": "pyjsg.parser.jsgParserParser.jsgParserParser.T__3",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_4": "pyjsg.parser.jsgParserParser.jsgParserParser.T__4",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_5": "pyjsg.parser.jsgParserParser.jsgParserParser.T__5",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_6": "pyjsg.parser.jsgParserParser.jsgParserParser.T__6",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_7": "pyjsg.parser.jsgParserParser.jsgParserParser.T__7",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_8": "pyjsg.parser.jsgParserParser.jsgParserParser.T__8",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_T_9": "pyjsg.parser.jsgParserParser.jsgParserParser.T__9",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_كومينت": "pyjsg.parser.jsgParserParser.jsgParserParser.COMMENT",
    "بيجسج_بارسير_جسج_بارسير_بارسير_جسج_بارسير_بارسير_نص": "pyjsg.parser.jsgParserParser.jsgParserParser.STRING",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_ANY": "pyjsg.parser.jsgParserLexer.jsgParserLexer.ANY",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_ID": "pyjsg.parser.jsgParserLexer.jsgParserLexer.ID",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_INT": "pyjsg.parser.jsgParserLexer.jsgParserLexer.INT",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_LEXER_CHAR_SET": "pyjsg.parser.jsgParserLexer.jsgParserLexer.LEXER_CHAR_SET",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_LEXER_ID": "pyjsg.parser.jsgParserLexer.jsgParserLexer.LEXER_ID",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_PASS": "pyjsg.parser.jsgParserLexer.jsgParserLexer.PASS",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_0": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__0",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_1": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__1",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_10": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__10",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_11": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__11",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_12": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__12",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_13": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__13",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_14": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__14",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_15": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__15",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_16": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__16",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_17": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__17",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_18": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__18",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_2": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__2",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_3": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__3",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_4": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__4",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_5": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__5",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_6": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__6",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_7": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__7",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_8": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__8",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_T_9": "pyjsg.parser.jsgParserLexer.jsgParserLexer.T__9",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_كومينت": "pyjsg.parser.jsgParserLexer.jsgParserLexer.COMMENT",
    "بيجسج_بارسير_جسج_بارسير_ليكسير_جسج_بارسير_ليكسير_نص": "pyjsg.parser.jsgParserLexer.jsgParserLexer.STRING",
    "بيجسج_جسجليب_لودير_ونكنون_TYPE_استثناء": "pyjsg.jsglib.loader.UNKNOWN_TYPE_EXCEPTION",
}

IMPORT_MODULES = ['pyjsg', 'pyjsg.jsglib.conformance', 'pyjsg.jsglib.empty', 'pyjsg.jsglib.jsg_anytype', 'pyjsg.jsglib.jsg_array', 'pyjsg.jsglib.jsg_context', 'pyjsg.jsglib.jsg_null', 'pyjsg.jsglib.jsg_object', 'pyjsg.jsglib.jsg_objectmap', 'pyjsg.jsglib.jsg_strings', 'pyjsg.jsglib.jsg_validateable', 'pyjsg.jsglib.loader', 'pyjsg.jsglib.logger', 'pyjsg.jsglib.typing_patch_37', 'pyjsg.parser.jsgParserLexer', 'pyjsg.parser.jsgParserParser', 'pyjsg.parser_impl.anonymousidentifierfactory']
IMPORT_CHECK = r"(?<![\w.])(?:pyjsg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJSG_HELP = [
    "# pyjsg - مكتبة pyjsg للغة APL",
]

_PYJSG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjsg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJSG_CONSTS:
        return PYJSG_CONSTS[word]
    if word in PYJSG_FUNCS:
        return PYJSG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJSG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJSG_TOKEN.sub(_pyjsg_replace, text)
