from app.charts import plot_rate_history
from app.vk_notify import send_vk_message

chart = plot_rate_history(days=7, filename="test.png")
send_vk_message(
    "Тест: сообщение с графиком USD/RUB за 7 дней",
    attachment_path=str(chart),
)
print("Отправлено")
