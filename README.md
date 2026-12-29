Last updated: 2026-12-05

# مكتبة oqpy للغة APL

مكتبة oqpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `oqpy`.

## التثبيت

```
عمار مكتبة تحميل oqpy
```

أو من داخل مشروعك:

```apl
استورد oqpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `oqpy`، فلازم تكون متسطبة:

```
pip install oqpy
```

## الكلمات اللي بتضيفها

**124 عنصراً عربياً** (الدوال: 118، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وقبي_أساس_OQ_بي_بيناري_يكسبريسيون` | `oqpy.base.OQPyBinaryExpression` | دالة |
| `وقبي_أساس_OQ_بي_بيناري_يكسبريسيون_إلى_است` | `oqpy.base.OQPyBinaryExpression.to_ast` | دالة |
| `وقبي_أساس_OQ_بي_وناري_يكسبريسيون` | `oqpy.base.OQPyUnaryExpression` | دالة |
| `وقبي_أساس_OQ_بي_وناري_يكسبريسيون_إلى_است` | `oqpy.base.OQPyUnaryExpression.to_ast` | دالة |
| `وقبي_أساس_OQ_بي_يكسبريسيون` | `oqpy.base.OQPyExpression` | دالة |
| `وقبي_أساس_OQ_بي_يكسبريسيون_إلى_است` | `oqpy.base.OQPyExpression.to_ast` | دالة |
| `وقبي_أساس_إلى_است` | `oqpy.base.to_ast` | دالة |
| `وقبي_أساس_ديتيكت_اند_كونفيرت_كونستانتس` | `oqpy.base.detect_and_convert_constants` | دالة |
| `وقبي_أساس_طبّق_إلى_است` | `oqpy.base.map_to_ast` | دالة |
| `وقبي_أساس_فار` | `oqpy.base.Var` | دالة |
| `وقبي_أساس_فار_إلى_است` | `oqpy.base.Var.to_ast` | دالة |
| `وقبي_أساس_فار_ماك_ديكلاراتيون_ستاتيمينت` | `oqpy.base.Var.make_declaration_statement` | دالة |
| `وقبي_أساس_كومبوت_ضرب_أنواع` | `oqpy.base.compute_product_types` | دالة |
| `وقبي_أساس_كومبوت_كوتينت_أنواع` | `oqpy.base.compute_quotient_types` | دالة |
| `وقبي_أساس_لوجيكال_اند` | `oqpy.base.logical_and` | دالة |
| `وقبي_أساس_لوجيكال_ور` | `oqpy.base.logical_or` | دالة |
| `وقبي_أساس_ماك_انوتاتيونس` | `oqpy.base.make_annotations` | دالة |
| `وقبي_أساس_مخزّن_يكسبريسيون_كونفيرتيبل` | `oqpy.base.CachedExpressionConvertible` | دالة |
| `وقبي_أساس_وبتيونال_است` | `oqpy.base.optional_ast` | دالة |
| `وقبي_أساس_يكسبر_مطابقات` | `oqpy.base.expr_matches` | دالة |
| `وقبي_أساس_يكسبريسيون_كونفيرتيبل` | `oqpy.base.ExpressionConvertible` | دالة |
| `وقبي_أساس_يملك_إلى_است` | `oqpy.base.HasToAst` | دالة |
| `وقبي_أساس_يملك_إلى_است_إلى_است` | `oqpy.base.HasToAst.to_ast` | دالة |
| `وقبي_بروجرام_بروجرام` | `oqpy.program.Program` | دالة |
| `وقبي_بروجرام_بروجرام_إلى_است` | `oqpy.program.Program.to_ast` | دالة |
| `وقبي_بروجرام_بروجرام_إلى_قاسم` | `oqpy.program.Program.to_qasm` | دالة |
| `وقبي_بروجرام_بروجرام_انوتات` | `oqpy.program.Program.annotate` | دالة |
| `وقبي_بروجرام_بروجرام_اوتوديكلار` | `oqpy.program.Program.autodeclare` | دالة |
| `وقبي_بروجرام_بروجرام_بارير` | `oqpy.program.Program.barrier` | دالة |
| `وقبي_بروجرام_بروجرام_براجما` | `oqpy.program.Program.pragma` | دالة |
| `وقبي_بروجرام_بروجرام_بلي` | `oqpy.program.Program.play` | دالة |
| `وقبي_بروجرام_بروجرام_تأخير` | `oqpy.program.Program.delay` | دالة |
| `وقبي_بروجرام_بروجرام_تضمين` | `oqpy.program.Program.include` | دالة |
| `وقبي_بروجرام_بروجرام_جات` | `oqpy.program.Program.gate` | دالة |
| `وقبي_بروجرام_بروجرام_حالة` | `oqpy.program.ProgramState` | دالة |
| `وقبي_بروجرام_بروجرام_حالة_أضف_ستاتيمينت` | `oqpy.program.ProgramState.add_statement` | دالة |
| `وقبي_بروجرام_بروجرام_حالة_أضف_يف_كلاوس` | `oqpy.program.ProgramState.add_if_clause` | دالة |
| `وقبي_بروجرام_بروجرام_حالة_أضف_يلس_كلاوس` | `oqpy.program.ProgramState.add_else_clause` | دالة |
| `وقبي_بروجرام_بروجرام_حالة_فيناليز_يف_كلاوس` | `oqpy.program.ProgramState.finalize_if_clause` | دالة |
| `وقبي_بروجرام_بروجرام_دو_يكسبريسيون` | `oqpy.program.Program.do_expression` | دالة |
| `وقبي_بروجرام_بروجرام_ديكريمينت` | `oqpy.program.Program.decrement` | دالة |
| `وقبي_بروجرام_بروجرام_ديكلار` | `oqpy.program.Program.declare` | دالة |
| `وقبي_بروجرام_بروجرام_ريتورنس` | `oqpy.program.Program.returns` | دالة |
| `وقبي_بروجرام_بروجرام_ريسيت` | `oqpy.program.Program.reset` | دالة |
| `وقبي_بروجرام_بروجرام_شيفت_سكال` | `oqpy.program.Program.shift_scale` | دالة |
| `وقبي_بروجرام_بروجرام_شيفت_فاس` | `oqpy.program.Program.shift_phase` | دالة |
| `وقبي_بروجرام_بروجرام_شيفت_فريكوينسي` | `oqpy.program.Program.shift_frequency` | دالة |
| `وقبي_بروجرام_بروجرام_ضبط` | `oqpy.program.Program.set` | دالة |
| `وقبي_بروجرام_بروجرام_ضبط_سكال` | `oqpy.program.Program.set_scale` | دالة |
| `وقبي_بروجرام_بروجرام_ضبط_فاس` | `oqpy.program.Program.set_phase` | دالة |
| `وقبي_بروجرام_بروجرام_ضبط_فريكوينسي` | `oqpy.program.Program.set_frequency` | دالة |
| `وقبي_بروجرام_بروجرام_فونكتيون_استدعاء` | `oqpy.program.Program.function_call` | دالة |
| `وقبي_بروجرام_بروجرام_كابتور` | `oqpy.program.Program.capture` | دالة |
| `وقبي_بروجرام_بروجرام_مود_يكوالس` | `oqpy.program.Program.mod_equals` | دالة |
| `وقبي_بروجرام_بروجرام_ميسور` | `oqpy.program.Program.measure` | دالة |
| `وقبي_بروجرام_بروجرام_ينكريمينت` | `oqpy.program.Program.increment` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس` | `oqpy.program.MergeCalStatementsPass` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_بروسيس_ستاتيمينت_قائمة` | `oqpy.program.MergeCalStatementsPass.process_statement_list` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_برانتشينج_ستاتيمينت` | `oqpy.program.MergeCalStatementsPass.visit_BranchingStatement` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_بروجرام` | `oqpy.program.MergeCalStatementsPass.visit_Program` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_سوبراوتين_ديفينيتيون` | `oqpy.program.MergeCalStatementsPass.visit_SubroutineDefinition` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_فور_ين_لوب` | `oqpy.program.MergeCalStatementsPass.visit_ForInLoop` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_كاليبراتيون_ستاتيمينت` | `oqpy.program.MergeCalStatementsPass.visit_CalibrationStatement` | دالة |
| `وقبي_بروجرام_ميرج_كال_ستاتيمينتس_باس_فيسيت_وهيل_لوب` | `oqpy.program.MergeCalStatementsPass.visit_WhileLoop` | دالة |
| `وقبي_بولس_بورت_فار` | `oqpy.pulse.PortVar` | دالة |
| `وقبي_بولس_فرام_فار` | `oqpy.pulse.FrameVar` | دالة |
| `وقبي_بولس_وافيفورم_فار` | `oqpy.pulse.WaveformVar` | دالة |
| `وقبي_تيمينج_OQ_دوراتيون_ليتيرال` | `oqpy.timing.OQDurationLiteral` | دالة |
| `وقبي_تيمينج_OQ_دوراتيون_ليتيرال_إلى_است` | `oqpy.timing.OQDurationLiteral.to_ast` | دالة |
| `وقبي_تيمينج_بوكس` | `oqpy.timing.Box` | دالة |
| `وقبي_تيمينج_كونفيرت_دوراتيون_إلى_عشري` | `oqpy.timing.convert_duration_to_float` | دالة |
| `وقبي_تيمينج_كونفيرت_عشري_إلى_دوراتيون` | `oqpy.timing.convert_float_to_duration` | دالة |
| `وقبي_تيمينج_ماك_دوراتيون` | `oqpy.timing.make_duration` | دالة |
| `وقبي_سوبراوتينيس_OQ_بي_ارجومينت` | `oqpy.subroutines.OQPyArgument` | دالة |
| `وقبي_سوبراوتينيس_OQ_بي_ارجومينت_فك_الضم` | `oqpy.subroutines.OQPyArgument.unzip` | دالة |
| `وقبي_سوبراوتينيس_ديكلار_وافيفورم_جينيراتور` | `oqpy.subroutines.declare_waveform_generator` | دالة |
| `وقبي_سوبراوتينيس_ديكلار_يكستيرن` | `oqpy.subroutines.declare_extern` | دالة |
| `وقبي_سوبراوتينيس_سوبراوتين` | `oqpy.subroutines.subroutine` | دالة |
| `وقبي_سوبراوتينيس_ينابل_مزخرف_ارجومينتس` | `oqpy.subroutines.enable_decorator_arguments` | دالة |
| `وقبي_كلاسيكال_أنواع_OQ_فهرس_يكسبريسيون` | `oqpy.classical_types.OQIndexExpression` | دالة |
| `وقبي_كلاسيكال_أنواع_OQ_فهرس_يكسبريسيون_إلى_است` | `oqpy.classical_types.OQIndexExpression.to_ast` | دالة |
| `وقبي_كلاسيكال_أنواع_OQ_فونكتيون_استدعاء` | `oqpy.classical_types.OQFunctionCall` | دالة |
| `وقبي_كلاسيكال_أنواع_OQ_فونكتيون_استدعاء_إلى_است` | `oqpy.classical_types.OQFunctionCall.to_ast` | دالة |
| `وقبي_كلاسيكال_أنواع_اري_فار` | `oqpy.classical_types.ArrayVar` | دالة |
| `وقبي_كلاسيكال_أنواع_اريريفيرينك` | `oqpy.classical_types.arrayreference_` | دالة |
| `وقبي_كلاسيكال_أنواع_انجل` | `oqpy.classical_types.angle_` | دالة |
| `وقبي_كلاسيكال_أنواع_انجل_فار` | `oqpy.classical_types.AngleVar` | دالة |
| `وقبي_كلاسيكال_أنواع_بيت` | `oqpy.classical_types.bit_` | دالة |
| `وقبي_كلاسيكال_أنواع_بيت_فار` | `oqpy.classical_types.BitVar` | دالة |
| `وقبي_كلاسيكال_أنواع_دوراتيون_فار` | `oqpy.classical_types.DurationVar` | دالة |
| `وقبي_كلاسيكال_أنواع_ستريتش_فار` | `oqpy.classical_types.StretchVar` | دالة |
| `وقبي_كلاسيكال_أنواع_صحيح` | `oqpy.classical_types.int_` | دالة |
| `وقبي_كلاسيكال_أنواع_صحيح_فار` | `oqpy.classical_types.IntVar` | دالة |
| `وقبي_كلاسيكال_أنواع_عشري` | `oqpy.classical_types.float_` | دالة |
| `وقبي_كلاسيكال_أنواع_عشري_فار` | `oqpy.classical_types.FloatVar` | دالة |
| `وقبي_كلاسيكال_أنواع_كومبليكس` | `oqpy.classical_types.complex_` | دالة |
| `وقبي_كلاسيكال_أنواع_كومبليكس_فار` | `oqpy.classical_types.ComplexVar` | دالة |
| `وقبي_كلاسيكال_أنواع_كونفيرت_مدى` | `oqpy.classical_types.convert_range` | دالة |
| `وقبي_كلاسيكال_أنواع_منطقي_فار` | `oqpy.classical_types.BoolVar` | دالة |
| `وقبي_كلاسيكال_أنواع_وينت` | `oqpy.classical_types.uint_` | دالة |
| `وقبي_كلاسيكال_أنواع_وينت_فار` | `oqpy.classical_types.UintVar` | دالة |
| `وقبي_كلاسيكال_أنواع_يدينتيفير` | `oqpy.classical_types.Identifier` | دالة |
| `وقبي_كلاسيكال_أنواع_يدينتيفير_إلى_است` | `oqpy.classical_types.Identifier.to_ast` | دالة |
| `وقبي_كوانتوم_أنواع_جات` | `oqpy.quantum_types.gate` | دالة |
| `وقبي_كوانتوم_أنواع_ديفكال` | `oqpy.quantum_types.defcal` | دالة |
| `وقبي_كوانتوم_أنواع_فيسيكال_كوبيتس` | `oqpy.quantum_types.PhysicalQubits` | دالة |
| `وقبي_كوانتوم_أنواع_كال` | `oqpy.quantum_types.Cal` | دالة |
| `وقبي_كوانتوم_أنواع_كوبيت` | `oqpy.quantum_types.Qubit` | دالة |
| `وقبي_كوانتوم_أنواع_كوبيت_إلى_است` | `oqpy.quantum_types.Qubit.to_ast` | دالة |
| `وقبي_كوانتوم_أنواع_كوبيت_ماك_ديكلاراتيون_ستاتيمينت` | `oqpy.quantum_types.Qubit.make_declaration_statement` | دالة |
| `وقبي_كوانتوم_أنواع_ينديكسيد_كوبيت_اري` | `oqpy.quantum_types.IndexedQubitArray` | دالة |
| `وقبي_كوانتوم_أنواع_ينديكسيد_كوبيت_اري_إلى_است` | `oqpy.quantum_types.IndexedQubitArray.to_ast` | دالة |
| `وقبي_كونترول_فلو_فور_ين` | `oqpy.control_flow.ForIn` | دالة |
| `وقبي_كونترول_فلو_مدى` | `oqpy.control_flow.Range` | دالة |
| `وقبي_كونترول_فلو_مدى_إلى_است` | `oqpy.control_flow.Range.to_ast` | دالة |
| `وقبي_كونترول_فلو_وهيل` | `oqpy.control_flow.While` | دالة |
| `وقبي_كونترول_فلو_يف` | `oqpy.control_flow.If` | دالة |
| `وقبي_كونترول_فلو_يلس` | `oqpy.control_flow.Else` | دالة |
| `وقبي_أساس_TYPE_تشيكينج` | `oqpy.base.TYPE_CHECKING` | ثابت |
| `وقبي_بروجرام_بروجرام_دوراتيون_MAX_ديجيتس` | `oqpy.program.Program.DURATION_MAX_DIGITS` | ثابت |
| `وقبي_تيمينج_TYPE_تشيكينج` | `oqpy.timing.TYPE_CHECKING` | ثابت |
| `وقبي_كلاسيكال_أنواع_TYPE_تشيكينج` | `oqpy.classical_types.TYPE_CHECKING` | ثابت |
| `وقبي_كوانتوم_أنواع_TYPE_تشيكينج` | `oqpy.quantum_types.TYPE_CHECKING` | ثابت |
| `وقبي_كونترول_فلو_TYPE_تشيكينج` | `oqpy.control_flow.TYPE_CHECKING` | ثابت |
