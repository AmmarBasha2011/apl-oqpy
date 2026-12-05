"""مولّد تلقائياً — مكتبة oqpy لـ APL.

مكتبة oqpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية oqpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OQPY_FUNCS = {
    "وقبي_أساس_OQ_بي_بيناري_يكسبريسيون": "oqpy.base.OQPyBinaryExpression",
    "وقبي_أساس_OQ_بي_بيناري_يكسبريسيون_إلى_است": "oqpy.base.OQPyBinaryExpression.to_ast",
    "وقبي_أساس_OQ_بي_وناري_يكسبريسيون": "oqpy.base.OQPyUnaryExpression",
    "وقبي_أساس_OQ_بي_وناري_يكسبريسيون_إلى_است": "oqpy.base.OQPyUnaryExpression.to_ast",
    "وقبي_أساس_OQ_بي_يكسبريسيون": "oqpy.base.OQPyExpression",
    "وقبي_أساس_OQ_بي_يكسبريسيون_إلى_است": "oqpy.base.OQPyExpression.to_ast",
    "وقبي_أساس_إلى_است": "oqpy.base.to_ast",
    "وقبي_أساس_ديتيكت_اند_كونفيرت_كونستانتس": "oqpy.base.detect_and_convert_constants",
    "وقبي_أساس_طبّق_إلى_است": "oqpy.base.map_to_ast",
    "وقبي_أساس_فار": "oqpy.base.Var",
    "وقبي_أساس_فار_إلى_است": "oqpy.base.Var.to_ast",
    "وقبي_أساس_فار_ماك_ديكلاراتيون_ستاتيمينت": "oqpy.base.Var.make_declaration_statement",
    "وقبي_أساس_كومبوت_ضرب_أنواع": "oqpy.base.compute_product_types",
    "وقبي_أساس_كومبوت_كوتينت_أنواع": "oqpy.base.compute_quotient_types",
    "وقبي_أساس_لوجيكال_اند": "oqpy.base.logical_and",
    "وقبي_أساس_لوجيكال_ور": "oqpy.base.logical_or",
    "وقبي_أساس_ماك_انوتاتيونس": "oqpy.base.make_annotations",
    "وقبي_أساس_مخزّن_يكسبريسيون_كونفيرتيبل": "oqpy.base.CachedExpressionConvertible",
    "وقبي_أساس_وبتيونال_است": "oqpy.base.optional_ast",
    "وقبي_أساس_يكسبر_مطابقات": "oqpy.base.expr_matches",
    "وقبي_أساس_يكسبريسيون_كونفيرتيبل": "oqpy.base.ExpressionConvertible",
    "وقبي_أساس_يملك_إلى_است": "oqpy.base.HasToAst",
    "وقبي_أساس_يملك_إلى_است_إلى_است": "oqpy.base.HasToAst.to_ast",
    "وقبي_بروجرام_بروجرام": "oqpy.program.Program",
    "وقبي_بروجرام_بروجرام_إلى_است": "oqpy.program.Program.to_ast",
    "وقبي_بروجرام_بروجرام_إلى_قاسم": "oqpy.program.Program.to_qasm",
    "وقبي_بروجرام_بروجرام_انوتات": "oqpy.program.Program.annotate",
    "وقبي_بروجرام_بروجرام_اوتوديكلار": "oqpy.program.Program.autodeclare",
    "وقبي_بروجرام_بروجرام_بارير": "oqpy.program.Program.barrier",
    "وقبي_بروجرام_بروجرام_براجما": "oqpy.program.Program.pragma",
    "وقبي_بروجرام_بروجرام_بلي": "oqpy.program.Program.play",
    "وقبي_بروجرام_بروجرام_تأخير": "oqpy.program.Program.delay",
    "وقبي_بروجرام_بروجرام_تضمين": "oqpy.program.Program.include",
    "وقبي_بروجرام_بروجرام_جات": "oqpy.program.Program.gate",
    "وقبي_بروجرام_بروجرام_حالة": "oqpy.program.ProgramState",
    "وقبي_بروجرام_بروجرام_حالة_أضف_ستاتيمينت": "oqpy.program.ProgramState.add_statement",
    "وقبي_بروجرام_بروجرام_حالة_أضف_يف_كلاوس": "oqpy.program.ProgramState.add_if_clause",
    "وقبي_بروجرام_بروجرام_حالة_أضف_يلس_كلاوس": "oqpy.program.ProgramState.add_else_clause",
    "وقبي_بروجرام_بروجرام_حالة_فيناليز_يف_كلاوس": "oqpy.program.ProgramState.finalize_if_clause",
    "وقبي_بروجرام_بروجرام_دو_يكسبريسيون": "oqpy.program.Program.do_expression",
    "وقبي_بروجرام_بروجرام_ديكريمينت": "oqpy.program.Program.decrement",
    "وقبي_بروجرام_بروجرام_ديكلار": "oqpy.program.Program.declare",
    "وقبي_بروجرام_بروجرام_ريتورنس": "oqpy.program.Program.returns",
    "وقبي_بروجرام_بروجرام_ريسيت": "oqpy.program.Program.reset",
    "وقبي_بروجرام_بروجرام_شيفت_سكال": "oqpy.program.Program.shift_scale",
    "وقبي_بروجرام_بروجرام_شيفت_فاس": "oqpy.program.Program.shift_phase",
    "وقبي_بروجرام_بروجرام_شيفت_فريكوينسي": "oqpy.program.Program.shift_frequency",
    "وقبي_بروجرام_بروجرام_ضبط": "oqpy.program.Program.set",
    "وقبي_بروجرام_بروجرام_ضبط_سكال": "oqpy.program.Program.set_scale",
    "وقبي_بروجرام_بروجرام_ضبط_فاس": "oqpy.program.Program.set_phase",
    "وقبي_بروجرام_بروجرام_ضبط_فريكوينسي": "oqpy.program.Program.set_frequency",
    "وقبي_بروجرام_بروجرام_فونكتيون_استدعاء": "oqpy.program.Program.function_call",
    "وقبي_بروجرام_بروجرام_كابتور": "oqpy.program.Program.capture",
    "وقبي_بروجرام_بروجرام_مود_يكوالس": "oqpy.program.Program.mod_equals",
    "وقبي_بروجرام_بروجرام_ميسور": "oqpy.program.Program.measure",
    "وقبي_بروجرام_بروجرام_ينكريمينت": "oqpy.program.Program.increment",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس": "oqpy.program.MergeCalStatementsPass",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_بروسيس_ستاتيمينت_قائمة": "oqpy.program.MergeCalStatementsPass.process_statement_list",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_برانتشينج_ستاتيمينت": "oqpy.program.MergeCalStatementsPass.visit_BranchingStatement",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_بروجرام": "oqpy.program.MergeCalStatementsPass.visit_Program",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_سوبراوتين_ديفينيتيون": "oqpy.program.MergeCalStatementsPass.visit_SubroutineDefinition",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_فور_ين_لوب": "oqpy.program.MergeCalStatementsPass.visit_ForInLoop",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_كاليبراتيون_ستاتيمينت": "oqpy.program.MergeCalStatementsPass.visit_CalibrationStatement",
    "وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_وهيل_لوب": "oqpy.program.MergeCalStatementsPass.visit_WhileLoop",
    "وقبي_بولس_بورت_فار": "oqpy.pulse.PortVar",
    "وقبي_بولس_فرام_فار": "oqpy.pulse.FrameVar",
    "وقبي_بولس_وافيفورم_فار": "oqpy.pulse.WaveformVar",
    "وقبي_تيمينج_OQ_دوراتيون_ليتيرال": "oqpy.timing.OQDurationLiteral",
    "وقبي_تيمينج_OQ_دوراتيون_ليتيرال_إلى_است": "oqpy.timing.OQDurationLiteral.to_ast",
    "وقبي_تيمينج_بوكس": "oqpy.timing.Box",
    "وقبي_تيمينج_كونفيرت_دوراتيون_إلى_عشري": "oqpy.timing.convert_duration_to_float",
    "وقبي_تيمينج_كونفيرت_عشري_إلى_دوراتيون": "oqpy.timing.convert_float_to_duration",
    "وقبي_تيمينج_ماك_دوراتيون": "oqpy.timing.make_duration",
    "وقبي_سوبراوتينيس_OQ_بي_ارجومينت": "oqpy.subroutines.OQPyArgument",
    "وقبي_سوبراوتينيس_OQ_بي_ارجومينت_فك_الضم": "oqpy.subroutines.OQPyArgument.unzip",
    "وقبي_سوبراوتينيس_ديكلار_وافيفورم_جينيراتور": "oqpy.subroutines.declare_waveform_generator",
    "وقبي_سوبراوتينيس_ديكلار_يكستيرن": "oqpy.subroutines.declare_extern",
    "وقبي_سوبراوتينيس_سوبراوتين": "oqpy.subroutines.subroutine",
    "وقبي_سوبراوتينيس_ينابل_مزخرف_ارجومينتس": "oqpy.subroutines.enable_decorator_arguments",
    "وقبي_كلاسيكال_أنواع_OQ_فهرس_يكسبريسيون": "oqpy.classical_types.OQIndexExpression",
    "وقبي_كلاسيكال_أنواع_OQ_فهرس_يكسبريسيون_إلى_است": "oqpy.classical_types.OQIndexExpression.to_ast",
    "وقبي_كلاسيكال_أنواع_OQ_فونكتيون_استدعاء": "oqpy.classical_types.OQFunctionCall",
    "وقبي_كلاسيكال_أنواع_OQ_فونكتيون_استدعاء_إلى_است": "oqpy.classical_types.OQFunctionCall.to_ast",
    "وقبي_كلاسيكال_أنواع_اري_فار": "oqpy.classical_types.ArrayVar",
    "وقبي_كلاسيكال_أنواع_اريريفيرينك": "oqpy.classical_types.arrayreference_",
    "وقبي_كلاسيكال_أنواع_انجل": "oqpy.classical_types.angle_",
    "وقبي_كلاسيكال_أنواع_انجل_فار": "oqpy.classical_types.AngleVar",
    "وقبي_كلاسيكال_أنواع_بيت": "oqpy.classical_types.bit_",
    "وقبي_كلاسيكال_أنواع_بيت_فار": "oqpy.classical_types.BitVar",
    "وقبي_كلاسيكال_أنواع_دوراتيون_فار": "oqpy.classical_types.DurationVar",
    "وقبي_كلاسيكال_أنواع_ستريتش_فار": "oqpy.classical_types.StretchVar",
    "وقبي_كلاسيكال_أنواع_صحيح": "oqpy.classical_types.int_",
    "وقبي_كلاسيكال_أنواع_صحيح_فار": "oqpy.classical_types.IntVar",
    "وقبي_كلاسيكال_أنواع_عشري": "oqpy.classical_types.float_",
    "وقبي_كلاسيكال_أنواع_عشري_فار": "oqpy.classical_types.FloatVar",
    "وقبي_كلاسيكال_أنواع_كومبليكس": "oqpy.classical_types.complex_",
    "وقبي_كلاسيكال_أنواع_كومبليكس_فار": "oqpy.classical_types.ComplexVar",
    "وقبي_كلاسيكال_أنواع_كونفيرت_مدى": "oqpy.classical_types.convert_range",
    "وقبي_كلاسيكال_أنواع_منطقي_فار": "oqpy.classical_types.BoolVar",
    "وقبي_كلاسيكال_أنواع_وينت": "oqpy.classical_types.uint_",
    "وقبي_كلاسيكال_أنواع_وينت_فار": "oqpy.classical_types.UintVar",
    "وقبي_كلاسيكال_أنواع_يدينتيفير": "oqpy.classical_types.Identifier",
    "وقبي_كلاسيكال_أنواع_يدينتيفير_إلى_است": "oqpy.classical_types.Identifier.to_ast",
    "وقبي_كوانتوم_أنواع_جات": "oqpy.quantum_types.gate",
    "وقبي_كوانتوم_أنواع_ديفكال": "oqpy.quantum_types.defcal",
    "وقبي_كوانتوم_أنواع_فيسيكال_كوبيتس": "oqpy.quantum_types.PhysicalQubits",
    "وقبي_كوانتوم_أنواع_كال": "oqpy.quantum_types.Cal",
    "وقبي_كوانتوم_أنواع_كوبيت": "oqpy.quantum_types.Qubit",
    "وقبي_كوانتوم_أنواع_كوبيت_إلى_است": "oqpy.quantum_types.Qubit.to_ast",
    "وقبي_كوانتوم_أنواع_كوبيت_ماك_ديكلاراتيون_ستاتيمينت": "oqpy.quantum_types.Qubit.make_declaration_statement",
    "وقبي_كوانتوم_أنواع_ينديكسيد_كوبيت_اري": "oqpy.quantum_types.IndexedQubitArray",
    "وقبي_كوانتوم_أنواع_ينديكسيد_كوبيت_اري_إلى_است": "oqpy.quantum_types.IndexedQubitArray.to_ast",
    "وقبي_كونترول_فلو_فور_ين": "oqpy.control_flow.ForIn",
    "وقبي_كونترول_فلو_مدى": "oqpy.control_flow.Range",
    "وقبي_كونترول_فلو_مدى_إلى_است": "oqpy.control_flow.Range.to_ast",
    "وقبي_كونترول_فلو_وهيل": "oqpy.control_flow.While",
    "وقبي_كونترول_فلو_يف": "oqpy.control_flow.If",
    "وقبي_كونترول_فلو_يلس": "oqpy.control_flow.Else",
}

OQPY_CONSTS = {
    "وقبي_أساس_TYPE_تشيكينج": "oqpy.base.TYPE_CHECKING",
    "وقبي_بروجرام_بروجرام_دوراتيون_MAX_ديجيتس": "oqpy.program.Program.DURATION_MAX_DIGITS",
    "وقبي_تيمينج_TYPE_تشيكينج": "oqpy.timing.TYPE_CHECKING",
    "وقبي_كلاسيكال_أنواع_TYPE_تشيكينج": "oqpy.classical_types.TYPE_CHECKING",
    "وقبي_كوانتوم_أنواع_TYPE_تشيكينج": "oqpy.quantum_types.TYPE_CHECKING",
    "وقبي_كونترول_فلو_TYPE_تشيكينج": "oqpy.control_flow.TYPE_CHECKING",
}

IMPORT_MODULES = ['oqpy', 'oqpy.base', 'oqpy.classical_types', 'oqpy.control_flow', 'oqpy.program', 'oqpy.pulse', 'oqpy.quantum_types', 'oqpy.subroutines', 'oqpy.timing']
IMPORT_CHECK = r"(?<![\w.])(?:oqpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OQPY_HELP = [
    "# oqpy - مكتبة oqpy للغة APL",
]

_OQPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _oqpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OQPY_CONSTS:
        return OQPY_CONSTS[word]
    if word in OQPY_FUNCS:
        return OQPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OQPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OQPY_TOKEN.sub(_oqpy_replace, text)
