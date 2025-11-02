#!/usr/bin/env python3
"""
توليد شرح لكل سطر: إما عبر OpenAI (إن وُجد المفتاح) أو بطريقة محلية احتياطية.
المطلوب: لا تترجم السطر ولا تختصره، بل تشرح المعنى بالعربية الحديثة تحت كل سطر.
"""
import os
import openai

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

def local_explain_line(line):
    l = line.strip()
    if not l:
        return "(سطر فارغ — لا محتوى للشرح)"
    if len(l) < 40:
        return f"هذا السطر يعبر عن فكرة موجزة: {l} — قد يكون ملخصًا أو جملة تعريفية تتطلب قراءة سياق أوسع لفهم كامل دلالته."
    keywords = {
        "الوجود": "يتعلق بمصطلح 'الوجود' عادة بمناقشات حول ما يعني أن يكون شيء حقيقيًا أو متحقّقًا.",
        "المعنى": "يتعلق بكيفيّة فهم القيمة أو الهدف أو الدلالة.",
        "الذات": "تشير إلى مفهوم 'الذات' في الفلسفة — الكيان الواعي أو الشخصية الفردية.",
        "الحرية": "تبحث في قدرة الفاعل على اتخاذ قرارات مستقلة من دون قسر."
    }
    for k,v in keywords.items():
        if k in l:
            return v + " هنا العبارة في السياق تشير إلى: " + l
    return f"شرح مبسّط: العبارة تعبر عن {('مقولة' if len(l.split())<6 else 'مقولة مركّبة')}؛ نقترح قراءة الجمل السابقة واللاحقة لفهمها كاملاً. النص: {l}"

def call_openai_for_explanations(lines, pdf_filename, page_number):
    openai.api_key = OPENAI_API_KEY
    prompt_lines = []
    for ln in lines:
        prompt_lines.append(ln if ln.strip() else "<EMPTY_LINE>")
    prompt = (
        "أنت مساعد يشرح نصًا فلسفيًا سطراً بسطر باللغة العربية الحديثة. لا تترجم السطر، "
        "لا تختصره، بل تحت كل سطر اكتب شرحًا واضحًا ومباشرًا لمعناه أو فكرته. "
        "إذا كان السطر فارغًا اكتب ملاحظة مفادها '(سطر فارغ — لا محتوى للشرح)'.\n\n"
        f"السياق: الملف {pdf_filename} — الصفحة {page_number}\n\n"
        "النص الأصلي (كل سطر في سطر منفصل):\n"
    )
    prompt += "\n".join(prompt_lines)
    prompt += "\n\nالرجاء إخراج النتيجة بصيغة: كل سطر من النص الأصلي متبوعًا بسطرة الشرح الخاصة به.\n"
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[
                {"role":"system", "content":"أنت مساعد لتفسير وشرح نصوص فلسفية بالعربية الحديثة."},
                {"role":"user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=2000,
        )
        return response['choices'][0]['message']['content']
    except Exception as e:
        print("OpenAI call failed:", e)
        return None

def explain_lines_for_page(lines, pdf_filename, page_number):
    if OPENAI_API_KEY:
        res = call_openai_for_explanations(lines, pdf_filename, page_number)
        if res:
            return res
    out_lines = []
    for ln in lines:
        out_lines.append(ln if ln.strip() else "(سطر فارغ)")
        explanation = local_explain_line(ln)
        out_lines.append(explanation)
        out_lines.append("")
    return "\n".join(out_lines)