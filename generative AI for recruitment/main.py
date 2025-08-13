from backend.generate import generate
from backend.send_email import send_email
from backend.extract_text_from_pdf import extract_text_from_pdf

resumes = []

email = 'insert here your email'

subject = 'AI report for recruitment'


final_report = ''

i = 0

for resume in resumes:

    i += 1

    value = str(i)

    text = extract_text_from_pdf(resume)

    ai_output = generate(text)

    final_report += '\n\n' + 'Candidate number' + ' ' + value + '\n\n' + ai_output


send_email(email, subject, final_report)
print(f'email has been sent to {email}')