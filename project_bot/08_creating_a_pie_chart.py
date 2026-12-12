#Мария
import os
import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from aiogram import Bot, Dispatcher, F
from sum import format_money

bot = Bot(token=os.environ["BOT_TOKEN"])
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")


#нейросеть начало
def create_chart(statistics_dict):

    sorted_items = sorted(
        statistics_dict.items(),
        key=lambda item: item[1],
        reverse=True
    )

    if len(sorted_items) > 8:

        chart_items = sorted_items[:7]

        other = sum(
            amount for category, amount
            in sorted_items[7:]
        )

        chart_items.append(
            ("Остальные категории", other)
        )

    else:

        chart_items = sorted_items

    labels = [
        category.capitalize()
        for category, amount in chart_items
    ]

    values = [
        amount
        for category, amount in chart_items
    ]

    total = sum(values)

    colors = [
        "#6489DC",
        "#62BAA5",
        "#BA95DF",
        "#F2BB69",
        "#E58B9B",
        "#76B9D4",
        "#A4BF78",
        "#9FA8DA"
    ]

    fig, ax = plt.subplots(figsize=(8, 8))

    try:

        fig.patch.set_facecolor("#F7F9FC")

        wedges, texts, autotexts = ax.pie(
            values,
            colors=colors,
            autopct=lambda p: (
                f"{p:.1f}%".replace(".", ",")
                if p >= 5 else ""
            ),
            startangle=90,
            pctdistance=0.82,
            wedgeprops={
                "width": 0.38,
                "edgecolor": "#F7F9FC",
                "linewidth": 1.5
            },
            textprops={
                "fontsize": 10,
                "color": "#26354D"
            }
        )

        ax.text(
            0, 0.05,
            format_money(total),
            ha="center",
            fontsize=23,
            fontweight="bold",
            color="#26354D"
        )

        ax.text(
            0, -0.13,
            "Всего потрачено",
            ha="center",
            fontsize=12,
            color="#677489"
        )

        ax.set_title(
            "Расходы за месяц",
            fontsize=21,
            fontweight="bold",
            color="#26354D",
            pad=20
        )

        legend_labels = []

        for label, amount in zip(labels, values):

            percent = amount / total * 100

            percent_text = (
                f"{percent:.1f}%".replace(".", ",")
            )

            legend_labels.append(
                f"{label} — {format_money(amount)} "
                f"({percent_text})"
            )

        ax.legend(
            wedges,
            legend_labels,
            loc="upper center",
            bbox_to_anchor=(0.5, -0.02),
            fontsize=11,
            frameon=False,
            labelspacing=0.8
        )

        ax.set_aspect("equal")

        buffer = io.BytesIO()

        fig.savefig(
            buffer,
            format="png",
            dpi=150,
            bbox_inches="tight",
            pad_inches=0.4,
            facecolor=fig.get_facecolor()
        )

        image_bytes = buffer.getvalue()

        buffer.close()

        return image_bytes

    finally:

        plt.close(fig)
        #нейросеть конец
