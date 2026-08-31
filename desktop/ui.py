import sys
from datetime import datetime

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QFrame,
    QGraphicsDropShadowEffect
)

from PySide6.QtCore import (
    Qt,
    QThread,
    Signal,
    QTimer
)

from .wake_word import WakeWordDetector

# =========================================================
# VOICE THREAD
# =========================================================

class JarvisThread(QThread):

    event_signal = Signal(str, str)

    def run(self):

        self.jarvis = WakeWordDetector(
            "jarvis",
            self.send_event
        )

        self.jarvis.start()

        self.exec()

    def send_event(self, event, data=""):

        self.event_signal.emit(
            event,
            data
        )

    def stop(self):

        if hasattr(self, "jarvis"):
            self.jarvis.stop()

        self.quit()

        # =========================================================
        # MAIN WINDOW
        # =========================================================

class JarvisWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "JARVIS // AI COMMAND CENTER"
        )

        self.resize(1200, 760)
        self.setMinimumSize(900, 620)

        self.setup_ui()

        # =================================================
        # CLOCK
        # =================================================

        self.clock_timer = QTimer(self)

        self.clock_timer.timeout.connect(
            self.update_clock
        )

        self.clock_timer.start(1000)

        self.update_clock()

        # =================================================
        # ORB ANIMATION
        # =================================================

        self.pulse_timer = QTimer(self)

        self.pulse_timer.timeout.connect(
            self.animate_orb
        )

        self.pulse = 0

        self.pulse_timer.start(120)

        # =================================================
        # VOICE ENGINE
        # =================================================

        self.voice_thread = JarvisThread()

        self.voice_thread.event_signal.connect(
            self.handle_event
        )

        self.voice_thread.start()

    # =====================================================
    # UI
    # =====================================================

    def setup_ui(self):

        central = QWidget()

        self.setCentralWidget(
            central
        )

        central.setStyleSheet("""
            QWidget {
                background-color: #02050a;
                color: #eaf7ff;
                font-family: "Segoe UI";
            }

            QFrame {
                background-color: #060b13;
                border: 1px solid #17304a;
                border-radius: 18px;
            }

            QPushButton {
                background-color: #07121f;
                color: #6f9fba;
                border: 1px solid #17415c;
                border-radius: 10px;
                padding: 10px 14px;
                font-size: 9px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #0b2535;
                color: #bff4ff;
                border: 1px solid #22d8ff;
            }

            QPushButton:pressed {
                background-color: #103c4d;
                color: #ffffff;
                border: 1px solid #8ef3ff;
            }

            QTextEdit {
                selection-background-color: #123e50;
            }

            QScrollBar:vertical {
                background: #03070d;
                width: 8px;
                margin: 4px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical {
                background: #16465e;
                border-radius: 4px;
                min-height: 35px;
            }
        """)

        # =================================================
        # MAIN LAYOUT
        # =================================================

        main = QVBoxLayout(central)

        main.setContentsMargins(
            26,
            20,
            26,
            22
        )

        main.setSpacing(14)

        # =================================================
        # HEADER
        # =================================================

        header = QHBoxLayout()

        header.setContentsMargins(
            4,
            0,
            4,
            0
        )

        # -----------------------------
        # TITLE
        # -----------------------------

        title_box = QVBoxLayout()

        title_box.setSpacing(2)


        title = QLabel(
            "J A R V I S"
        )

        title.setStyleSheet("""
            QLabel {
                color: #e9fbff;
                font-size: 29px;
                font-weight: bold;
                letter-spacing: 9px;
                border: none;
            }
        """)

        subtitle = QLabel(
            "PERSONAL ARTIFICIAL INTELLIGENCE SYSTEM"
        )

        subtitle.setStyleSheet("""
            QLabel {
                color: #26718a;
                font-size: 8px;
                letter-spacing: 3px;
                border: none;
            }
        """)

        title_box.addWidget(
            title
        )

        title_box.addWidget(
            subtitle
        )

        header.addLayout(
            title_box
        )

        header.addStretch()

        # -----------------------------
        # CLOCK
        # -----------------------------

        clock_box = QVBoxLayout()

        clock_box.setSpacing(1)

        self.time_label = QLabel(
            "00:00:00"
        )

        self.time_label.setAlignment(
            Qt.AlignRight
        )

        self.time_label.setStyleSheet("""
            QLabel {
                color: #bff5ff;
                font-size: 20px;
                font-weight: bold;
                border: none;
            }
        """)

        self.date_label = QLabel(
            "LOADING..."
        )

        self.date_label.setAlignment(
            Qt.AlignRight
        )

        self.date_label.setStyleSheet("""
            QLabel {
                color: #397087;
                font-size: 8px;
                letter-spacing: 2px;
                border: none;
            }
        """)

        clock_box.addWidget(
            self.time_label
        )

        clock_box.addWidget(
            self.date_label
        )

        header.addLayout(
            clock_box
        )

        main.addLayout(
            header
        )

        # =================================================
        # MAIN CONTENT
        # =================================================

        content = QHBoxLayout()

        content.setSpacing(16)

        # =================================================
        # LEFT PANEL
        # =================================================

        left = QFrame()

        # Visual-only panel glow.
        left_glow = QGraphicsDropShadowEffect(left)
        left_glow.setBlurRadius(28)
        left_glow.setOffset(0, 0)
        left_glow.setColor(Qt.black)
        left.setGraphicsEffect(left_glow)

        left.setMinimumWidth(360)
        left.setMaximumWidth(480)


        left_layout = QVBoxLayout(left)

        left_layout.setContentsMargins(
            24,
            22,
            24,
            22
        )

        left_layout.setSpacing(8)

        # -----------------------------
        # CORE TITLE
        # -----------------------------

        core_title = QLabel(
            "◈ CORE SYSTEM"
        )

        core_title.setAlignment(
            Qt.AlignCenter
        )

        core_title.setStyleSheet("""
            QLabel {
                color: #3a9bb6;
                font-size: 9px;
                font-weight: bold;
                letter-spacing: 3px;
                border: none;
            }
        """)

        left_layout.addWidget(
            core_title
        )

        # =================================================
        # ORB AREA
        # =================================================

        orb_area = QWidget()

        orb_layout = QVBoxLayout(
            orb_area
        )

        orb_layout.setContentsMargins(
            0,
            10,
            0,
            5
        )

        orb_layout.setAlignment(
            Qt.AlignCenter
        )

        self.orb = QLabel(
            "J"
        )

        # Visual-only glow; does not affect voice or command functionality.
        orb_glow = QGraphicsDropShadowEffect(self.orb)
        orb_glow.setBlurRadius(45)
        orb_glow.setOffset(0, 0)
        orb_glow.setColor(Qt.cyan)
        self.orb.setGraphicsEffect(orb_glow)

        self.orb.setFixedSize(
            270,
            270
        )

        self.orb.setAlignment(
            Qt.AlignCenter
        )

        self.set_orb(
            "standby"
        )

        orb_layout.addWidget(
            self.orb,
            alignment=Qt.AlignCenter
        )


        left_layout.addWidget(
            orb_area,
            1
        )

        # =================================================
        # STATUS
        # =================================================

        self.status_label = QLabel(
            "SYSTEM STANDBY"
        )

        self.status_label.setAlignment(
            Qt.AlignCenter
        )

        self.status_label.setStyleSheet("""
            QLabel {
                color: #d5f8ff;
                font-size: 13px;
                font-weight: bold;
                letter-spacing: 4px;
                border: none;
            }
        """)

        left_layout.addWidget(
            self.status_label
        )

        # =================================================
        # SUBTITLE
        # =================================================

        self.subtitle = QLabel(
            'AWAITING "HEY JARVIS"'
        )

        self.subtitle.setAlignment(
            Qt.AlignCenter
        )

        self.subtitle.setStyleSheet("""
            QLabel {
                color: #28667a;
                font-size: 9px;
                letter-spacing: 2px;
                border: none;
            }
        """)

        left_layout.addWidget(
            self.subtitle
        )

        # Space between status and quick commands

        left_layout.addStretch(
            1
        )

        # =================================================
        # QUICK COMMANDS
        # =================================================

        quick_title = QLabel(
            "QUICK COMMANDS"
        )

        quick_title.setAlignment(
            Qt.AlignCenter
        )

        quick_title.setStyleSheet("""
            QLabel {
                color: #347c95;
                font-size: 8px;
                font-weight: bold;
                letter-spacing: 3px;
                border: none;
                margin-top: 5px;
            }
        """)

        left_layout.addWidget(
            quick_title
        )

        buttons = QHBoxLayout()

        buttons.setSpacing(8)

        # TIME

        time_btn = QPushButton(
            "TIME"
        )

        time_btn.clicked.connect(
            self.show_time
        )

        # SEARCH

        search_btn = QPushButton(
            "SEARCH"
        )

        search_btn.clicked.connect(
            lambda: self.add_message(
                "JARVIS",
                'Say "Hey Jarvis, search ..."'
            )
        )

        # CLEAR

        clear_btn = QPushButton(
            "CLEAR"
        )

        clear_btn.clicked.connect(
            self.clear_conversation
        )

        buttons.addWidget(
            time_btn
        )

        buttons.addWidget(
            search_btn
        )

        buttons.addWidget(
            clear_btn
        )

        left_layout.addLayout(
            buttons
        )


        content.addWidget(
            left,
            1
        )

        # =================================================
        # RIGHT PANEL
        # =================================================

        right = QFrame()

        # Visual-only panel glow.
        right_glow = QGraphicsDropShadowEffect(right)
        right_glow.setBlurRadius(28)
        right_glow.setOffset(0, 0)
        right_glow.setColor(Qt.black)
        right.setGraphicsEffect(right_glow)

        right_layout = QVBoxLayout(right)

        right_layout.setContentsMargins(
            20,
            18,
            20,
            18
        )

        right_layout.setSpacing(12)

        # =================================================
        # CONVERSATION HEADER
        # =================================================

        top = QHBoxLayout()


        conversation_title = QLabel(
            "LIVE COMMAND STREAM"
        )

        conversation_title.setStyleSheet("""
            QLabel {
                color: #ccefff;
                font-size: 11px;
                font-weight: bold;
                letter-spacing: 3px;
                border: none;
            }
        """)

        top.addWidget(
            conversation_title
        )

        top.addStretch()


        self.stream_status = QLabel(
            "● LISTENING"
        )

        self.stream_status.setStyleSheet("""
            QLabel {
                color: #42f2ae;
                font-size: 8px;
                font-weight: bold;
                border: none;
            }
        """)


        top.addWidget(
            self.stream_status
        )

        right_layout.addLayout(
            top
        )

        # =================================================
        # CONVERSATION
        # =================================================

        self.conversation = QTextEdit()

        self.conversation.setReadOnly(
            True
        )

        self.conversation.setStyleSheet("""
            QTextEdit {
                background-color: #02060b;
                border: 1px solid #123149;
                border-radius: 14px;
                padding: 16px;
                color: #d9f4ff;
                font-size: 12px;
                font-family: "Consolas";
            }

            QScrollBar:vertical {
                background: #03070d;
                width: 7px;
                margin: 3px;
            }

            QScrollBar::handle:vertical {
                background: #1b536b;
                border-radius: 3px;
                min-height: 30px;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        right_layout.addWidget(
            self.conversation,
            1
        )

        # =================================================
        # HINT
        # =================================================

        hint = QLabel(
            'MIC ACTIVE  •  SAY "HEY JARVIS"  •  VOICE COMMAND READY'
        )

        hint.setAlignment(
            Qt.AlignCenter
        )

        hint.setStyleSheet("""
            QLabel {
                color: #286075;
                font-size: 8px;
                letter-spacing: 2px;
                border: none;
                padding-top: 3px;
            }
        """)

        right_layout.addWidget(
            hint
        )


        content.addWidget(
            right,
            2
        )

        # =================================================
        # ADD CONTENT
        # =================================================

        main.addLayout(
            content,
            1
        )

    # =====================================================
    # CLOCK
    # =====================================================

    def update_clock(self):

        now = datetime.now()

        self.time_label.setText(
            now.strftime("%I:%M:%S %p")
        )

        self.date_label.setText(
            now.strftime("%A  •  %B %d, %Y")
        )

    # =====================================================
    # TIME BUTTON
    # =====================================================

    def show_time(self):

        now = datetime.now()

        self.add_message(
            "JARVIS",
            f"It is {now.strftime('%I:%M %p')}."
        )

    # =====================================================
    # ORB
    # =====================================================

    def set_orb(self, state):

        states = {

            "standby": (
                "#26384f",
                "#0a111c"
            ),

            "active": (
                "#35e89b",
                "#092117"
            ),

            "command": (
                "#4d8dff",
                "#0a162b"
            ),

            "speaking": (
                "#a66cff",
                "#170d2b"
            ),

            "executing": (
                "#ffc857",
                "#211b09"
            )
        }

        border, background = states.get(
            state,
            states["standby"]
        )

        self.orb.setStyleSheet(f"""
            QLabel {{
                background: qradialgradient(
                    cx: 0.5, cy: 0.45,
                    radius: 0.68,
                    fx: 0.5, fy: 0.45,
                    stop: 0 {background},
                    stop: 0.48 #07131f,
                    stop: 0.78 #040a12,
                    stop: 1 #02050a
                );
                color: #f2fdff;
                border: 4px solid {border};
                border-radius: 135px;
                font-size: 82px;
                font-weight: bold;
            }}
        """)


    # =====================================================
    # ORB PULSE
    # =====================================================

    def animate_orb(self):

        if not hasattr(
            self,
            "orb"
        ):
            return


        self.pulse += 1


        size = 76 + (
            self.pulse % 6
        )


        current = self.orb.styleSheet()


        self.orb.setStyleSheet(
            current.replace(
                "font-size: 82px;",
                f"font-size: {size}px;"
            )
        )

    # =====================================================
    # EVENTS
    # =====================================================

    def handle_event(
        self,
        event,
        data
    ):

        if event == "listening":

            self.status_label.setText(
                "SYSTEM LISTENING"
            )

            self.subtitle.setText(
                'AWAITING "HEY JARVIS"'
            )

            self.stream_status.setText(
                "● LISTENING"
            )

            self.set_orb(
                "standby"
            )

        elif event == "activated":

            self.status_label.setText(
                "JARVIS ACTIVATED"
            )

            self.subtitle.setText(
                "VOICE INTERFACE ACTIVE"
            )

            self.stream_status.setText(
                "● ACTIVATED"
            )

            self.set_orb(
                "active"
            )

            self.add_message(
                "YOU",
                "Hey Jarvis"
            )

            self.add_message(
                "JARVIS",
                "Yes, how can I help?"
            )

        elif event == "listening_command":

            self.status_label.setText(
                "LISTENING FOR COMMAND"
            )

            self.subtitle.setText(
                "SPEAK YOUR COMMAND"
            )

            self.stream_status.setText(
                "● LISTENING FOR COMMAND"
            )

            self.set_orb(
                "command"
            )

        elif event == "command":

            self.status_label.setText(
                "EXECUTING COMMAND"
            )

            self.subtitle.setText(
                "PROCESSING REQUEST"
            )

            self.stream_status.setText(
                "● EXECUTING"
            )

            self.set_orb(
                "executing"
            )

            self.add_message(
                "YOU",
                data
            )

        elif event == "response":

            self.add_message(
                "JARVIS",
                data
            )

        elif event == "speaking":

            self.status_label.setText(
                "JARVIS SPEAKING"
            )

            self.subtitle.setText(
                "VOICE RESPONSE ACTIVE"
            )

            self.stream_status.setText(
                "● SPEAKING"
            )

            self.set_orb(
                "speaking"
            )

    # =====================================================
    # MESSAGE
    # =====================================================

    def add_message(
        self,
        sender,
        message
    ):

        if sender.upper() == "YOU":

            label_color = "#48cfff"
            background = "#061522"

        else:

            label_color = "#42f2ae"
            background = "#061710"


        self.conversation.append(
            f"""
            <div style="
                margin-bottom:14px;
                padding:12px;
                background:{background};
                border-left:3px solid {label_color};
                border-radius:6px;
            ">

            <span style="
                color:{label_color};
                font-size:9px;
                font-weight:bold;
                letter-spacing:1px;
            ">
            {sender.upper()}
            </span>

            <br>

            <span style="
                color:#d6edf5;
                font-size:12px;
            ">
            {message}
            </span>

            </div>
            """
        )

    # =====================================================
    # CLEAR
    # =====================================================

    def clear_conversation(self):

        self.conversation.clear()

        self.add_message(
            "JARVIS",
            "Conversation stream cleared."
        )

    # =====================================================
    # CLOSE
    # =====================================================

    def closeEvent(
        self,
        event
    ):
        self.clock_timer.stop()

        self.pulse_timer.stop()

        if self.voice_thread:

            self.voice_thread.stop()

            self.voice_thread.wait(
                2000
            )

        event.accept()

# =========================================================
# RUN
# =========================================================

def run():

    app = QApplication(
        sys.argv
    )

    app.setStyle(
        "Fusion"
    )

    window = JarvisWindow()

    window.show()

    sys.exit(
        app.exec()
    )

if __name__ == "__main__":

    run()