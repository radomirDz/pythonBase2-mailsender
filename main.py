from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
from dotenv import load_dotenv
import os


load_dotenv()

completed_modules = ['Pyton Введение', 'Введение в JavaScript', 'Введение в C#', 'Основы JavaScript']
in_progress_modules = ['Основы Python', 'Api веб-сервисов', 'Основы python и мат. статистики']
time = "3 года"

from_email = os.getenv("FROM_EMAIL")
to_email = os.getenv("TO_EMAIL")
password = os.getenv("EMAIL_PASSWORD")

msg = MIMEMultipart()
msg["From"] = from_email
msg["To"] = to_email
msg["Subject"] = "Моё обучение"

completed_any_modules = input("Вы прошли хотя бы 1 модуль?: ").lower().strip()

if completed_any_modules == 'да': 
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {', '.join(completed_modules)}! Сейчас я работаю над модулями {', '.join(in_progress_modules)}. Обучение мне нравится, я получил море знаний!"
elif completed_any_modules == 'нет': 
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. Сейчас я работаю над модулями {', '.join(in_progress_modules)}. Пока что я улучшаю свои навыки и узнаю много нового!"
else:
    text = f"Привет Мама(Папа), я занимаюсь в школе третье место уже {time}. В процессе я выполнил модули: {', '.join(completed_modules)}! Сейчас я работаю над модулями {', '.join(in_progress_modules)}. Обучение мне нравится, я получил море знаний!"

# msg.attach(MIMEText(text, "plain", "utf-8"))
# server = smtplib.SMTP_SSL('smtp.yandex.com:465')
# server.login(from_email, password)
# server.sendmail(from_email, to_email, msg.as_string())
# server.quit()
print(os.getenv("EMAIL_PASSWORD"))