from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Dict, List

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import Screen

from storage import add_record, load_records
from utils import bmi_category, calculate_bmi, validate_inputs

PROJECT_DIR = Path(__file__).resolve().parent
GRAPH_FILE = PROJECT_DIR / "bmi_trend.png"


class InputScreen(Screen):
    def on_calculate(self) -> None:
        app = App.get_running_app()
        app.process_bmi(
            self.ids.name_input.text,
            self.ids.height_input.text,
            self.ids.weight_input.text,
        )


class ResultScreen(Screen):
    pass


class HistoryScreen(Screen):
    def refresh(self, records: List[Dict]) -> None:
        history_list = self.ids.history_list
        history_list.clear_widgets()

        if not records:
            history_list.add_widget(
                Label(
                    text="No BMI records yet. Calculate BMI to see history.",
                    size_hint_y=None,
                    height=50,
                    halign="left",
                    valign="middle",
                    color=(0.2, 0.2, 0.2, 1),
                )
            )
            return

        for record in reversed(records):
            text = (
                f"{record['date']}\n"
                f"{record['name']} | Height: {record['height_cm']} cm | "
                f"Weight: {record['weight_kg']} kg | BMI: {record['bmi']} "
                f"({record['category']})"
            )
            label = Label(
                text=text,
                size_hint_y=None,
                height=82,
                halign="left",
                valign="middle",
                color=(0.12, 0.12, 0.12, 1),
            )
            label.bind(size=lambda instance, _: setattr(instance, "text_size", (instance.width - 20, None)))
            history_list.add_widget(label)


class GraphScreen(Screen):
    def refresh(self, records: List[Dict]) -> None:
        if not records:
            self.ids.graph_status_label.text = "No data yet. Add records to see trend graph."
            self.ids.trend_image.source = ""
            return

        x_values = list(range(1, len(records) + 1))
        y_values = [float(record["bmi"]) for record in records]
        x_labels = [record["date"][5:10] for record in records]

        fig, axis = plt.subplots(figsize=(6, 4), dpi=160)
        axis.plot(x_values, y_values, marker="o", linewidth=2.5, color="#2E86DE")
        axis.fill_between(x_values, y_values, color="#2E86DE", alpha=0.12)
        axis.set_title("BMI Trend", fontsize=14, pad=12)
        axis.set_xlabel("Record Date (MM-DD)")
        axis.set_ylabel("BMI")
        axis.set_xticks(x_values)
        axis.set_xticklabels(x_labels, rotation=35, ha="right", fontsize=8)
        axis.grid(alpha=0.25)
        fig.tight_layout()
        fig.savefig(GRAPH_FILE)
        plt.close(fig)

        self.ids.graph_status_label.text = f"Showing {len(records)} record(s)."
        self.ids.trend_image.source = str(GRAPH_FILE)
        self.ids.trend_image.reload()


class BMIApp(App):
    def build(self):
        self.title = "BMI Calculator"
        self.records = load_records()
        return Builder.load_file("ui.kv")

    def on_start(self) -> None:
        self.refresh_history()
        self.refresh_graph()

    def process_bmi(self, name: str, height_text: str, weight_text: str) -> None:
        is_valid, error_message = validate_inputs(name, height_text, weight_text)
        if not is_valid:
            self.show_error("Invalid Input", error_message)
            return

        height_cm = float(height_text)
        weight_kg = float(weight_text)

        bmi_raw = calculate_bmi(height_cm, weight_kg)
        bmi = round(bmi_raw, 2)
        category, color = bmi_category(bmi_raw)

        result_screen = self.root.get_screen("result")
        result_screen.ids.bmi_value_label.text = f"BMI Value: {bmi:.2f}"
        result_screen.ids.category_label.text = f"Category: {category}"
        result_screen.ids.category_label.color = color

        record = {
            "name": name.strip(),
            "height_cm": round(height_cm, 1),
            "weight_kg": round(weight_kg, 1),
            "bmi": bmi,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        self.records = add_record(record)
        self.refresh_history()
        self.refresh_graph()

        self.root.current = "result"

    def refresh_history(self) -> None:
        history_screen = self.root.get_screen("history")
        history_screen.refresh(self.records)

    def refresh_graph(self) -> None:
        graph_screen = self.root.get_screen("graph")
        graph_screen.refresh(self.records)

    def show_error(self, title: str, message: str) -> None:
        popup = Popup(
            title=title,
            content=Label(text=message, halign="center", valign="middle"),
            size_hint=(0.8, 0.35),
            auto_dismiss=True,
        )
        popup.open()

    def go_to_new_entry(self) -> None:
        input_screen = self.root.get_screen("input")
        input_screen.ids.name_input.text = ""
        input_screen.ids.height_input.text = ""
        input_screen.ids.weight_input.text = ""
        self.root.current = "input"


if __name__ == "__main__":
    BMIApp().run()
