import datetime
import io
import sys
import types
import unittest
from contextlib import redirect_stdout
from unittest.mock import MagicMock, patch


def _install_qt_and_dotenv_stubs() -> None:
    """Install minimal stubs for PyQt5 and dotenv when not installed."""
    if "dotenv" not in sys.modules:
        dotenv_mod = types.ModuleType("dotenv")
        dotenv_mod.load_dotenv = lambda *a, **kw: None
        sys.modules["dotenv"] = dotenv_mod

    if "PyQt5" not in sys.modules:
        pyqt5 = types.ModuleType("PyQt5")
        qtcore = types.ModuleType("PyQt5.QtCore")
        qtgui = types.ModuleType("PyQt5.QtGui")
        qtwidgets = types.ModuleType("PyQt5.QtWidgets")

        class _Dummy:
            AlignCenter = 0

            def __init__(self, *a, **kw):
                self._text = ""

            def __getattr__(self, name):
                return lambda *a, **kw: None

            def text(self):
                return self._text

            def setText(self, val):
                self._text = val

            def clear(self):
                self._text = ""

        class _Signal:
            def connect(self, fn):
                pass

        class _Button(_Dummy):
            clicked = _Signal()

        class _Timer(_Dummy):
            timeout = _Signal()
            _active = False

            def isActive(self):
                return self._active

            def start(self, *a):
                self._active = True

            def stop(self):
                self._active = False

        qtcore.Qt = _Dummy
        qtcore.QTime = _Dummy
        qtcore.QTimer = _Timer
        qtgui.QFont = _Dummy
        qtgui.QFontDatabase = _Dummy
        qtwidgets.QApplication = _Dummy
        qtwidgets.QLabel = _Dummy
        qtwidgets.QLineEdit = _Dummy
        qtwidgets.QPushButton = _Button
        qtwidgets.QVBoxLayout = _Dummy
        qtwidgets.QHBoxLayout = _Dummy
        qtwidgets.QWidget = _Dummy

        sys.modules["PyQt5"] = pyqt5
        sys.modules["PyQt5.QtCore"] = qtcore
        sys.modules["PyQt5.QtGui"] = qtgui
        sys.modules["PyQt5.QtWidgets"] = qtwidgets


_install_qt_and_dotenv_stubs()

import alarm_clock
import banking
import calculator
import compound_interest
import countdown
import credit_card
import diceRoller
import email_mine
import encryption
import hangman
import menu
import number_guess
import quiz
import rockPaperScissor
import shopping_cart
import slot_machine
import stop_watch
import temperature
import weather
import weight_converter


class TestCalculator(unittest.TestCase):
    def test_operations(self):
        self.assertEqual(calculator.calculate("+", 2, 3), 5)
        self.assertEqual(calculator.calculate("-", 5, 2), 3)
        self.assertEqual(calculator.calculate("*", 4, 3), 12)
        self.assertEqual(calculator.calculate("/", 10, 3), 3.333)
        self.assertIsNone(calculator.calculate("/", 10, 0))
        self.assertIsNone(calculator.calculate("^", 2, 3))

    def test_invalid_numeric_input(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["+", "abc", "2"]), redirect_stdout(buf):
            calculator.main()
        self.assertIn("Enter valid numbers!", buf.getvalue())


class TestDiceRoller(unittest.TestCase):
    def test_roll_dice_range(self):
        rolls = diceRoller.roll_dice(5)
        self.assertEqual(len(rolls), 5)
        self.assertTrue(all(1 <= r <= 6 for r in rolls))

    def test_invalid_and_non_positive_input(self):
        buf = io.StringIO()
        with patch("builtins.input", return_value="abc"), redirect_stdout(buf):
            diceRoller.main()
        self.assertIn("Enter a valid integer!", buf.getvalue())

        buf = io.StringIO()
        with patch("builtins.input", return_value="0"), redirect_stdout(buf):
            diceRoller.main()
        self.assertIn("greater than 0", buf.getvalue())


class TestAlarmClock(unittest.TestCase):
    def test_parse_alarm_time(self):
        self.assertEqual(alarm_clock.parse_alarm_time("07:30:05"), datetime.time(7, 30, 5))
        self.assertIsNone(alarm_clock.parse_alarm_time("25:00:00"))
        self.assertIsNone(alarm_clock.parse_alarm_time("not-a-time"))

    def test_next_alarm_datetime(self):
        now = datetime.datetime(2026, 1, 1, 10, 0, 0)
        later = alarm_clock.next_alarm_datetime(datetime.time(11, 0, 0), now)
        earlier = alarm_clock.next_alarm_datetime(datetime.time(9, 0, 0), now)
        self.assertEqual(later, datetime.datetime(2026, 1, 1, 11, 0, 0))
        self.assertEqual(earlier, datetime.datetime(2026, 1, 2, 9, 0, 0))

    def test_invalid_alarm_exits_cleanly(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            alarm_clock.set_alarm("99:99:99")
        self.assertIn("Invalid time format!", buf.getvalue())


class TestWeatherApp(unittest.TestCase):
    def test_empty_city(self):
        app = weather.WeatherApp()
        app.city_input.setText("   ")
        with patch.dict("os.environ", {"WEATHER_API_KEY": "test_key"}):
            app.get_weather()
        self.assertIn("Please enter a city name", app.temperature_label.text())

    def test_missing_api_key(self):
        app = weather.WeatherApp()
        with patch.dict("os.environ", {}, clear=True):
            app.get_weather()
        self.assertIn("API Key Missing", app.temperature_label.text())

    def test_valid_weather_uses_params_and_timeout(self):
        app = weather.WeatherApp()
        app.city_input.setText("London")
        mock_resp = MagicMock()
        mock_resp.json.return_value = {
            "cod": 200,
            "main": {"temp": 293.15},
            "weather": [{"id": 800, "description": "clear sky"}],
        }
        with patch.dict("os.environ", {"WEATHER_API_KEY": "test_key"}), patch(
            "weather.requests.get", return_value=mock_resp
        ) as mock_get:
            app.get_weather()
        mock_get.assert_called_once_with(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": "London", "appid": "test_key"},
            timeout=10,
        )
        self.assertEqual(app.temperature_label.text(), "20°C")
        self.assertEqual(app.description_label.text(), "clear sky")

    def test_malformed_json_handled(self):
        app = weather.WeatherApp()
        app.city_input.setText("London")
        mock_resp = MagicMock()
        mock_resp.json.return_value = {"cod": 200}
        with patch.dict("os.environ", {"WEATHER_API_KEY": "test_key"}), patch(
            "weather.requests.get", return_value=mock_resp
        ):
            app.get_weather()
        self.assertIn("Invalid response", app.temperature_label.text())


class TestBanking(unittest.TestCase):
    def test_decimal_deposit_and_withdraw(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["2", "10.50", "3", "4.25", "1", "4"]), redirect_stdout(buf):
            banking.main()
        out = buf.getvalue()
        self.assertIn("$10.50 is deposited", out)
        self.assertIn("$4.25 is withdrawn", out)
        self.assertIn("Your total balance is $6.25", out)


class TestCreditCard(unittest.TestCase):
    def test_luhn_validation(self):
        self.assertTrue(credit_card.is_valid_luhn("4532-0151-1283-0366"))
        self.assertFalse(credit_card.is_valid_luhn("4532-0151-1283-0367"))
        self.assertIsNone(credit_card.is_valid_luhn("0"))
        self.assertIsNone(credit_card.is_valid_luhn("123456"))
        self.assertIsNone(credit_card.is_valid_luhn("abcd"))


class TestEmailMine(unittest.TestCase):
    def test_parse_email(self):
        self.assertEqual(email_mine.parse_email("user@example.com"), ("user", "example.com"))
        self.assertIsNone(email_mine.parse_email("@"))
        self.assertIsNone(email_mine.parse_email("user@"))
        self.assertIsNone(email_mine.parse_email("@example.com"))
        self.assertIsNone(email_mine.parse_email("a@b@c.com"))
        self.assertIsNone(email_mine.parse_email("user@localhost"))


class TestNumberGuess(unittest.TestCase):
    def test_prints_guess_count(self):
        buf = io.StringIO()
        with patch("number_guess.random.randint", return_value=42), patch(
            "builtins.input", side_effect=["10", "50", "42"]
        ), redirect_stdout(buf):
            number_guess.main()
        self.assertIn("in 3 guesses", buf.getvalue())


class TestMenu(unittest.TestCase):
    def test_currency_formatting(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["pizza", "nachos", "q"]), redirect_stdout(buf):
            menu.main()
        out = buf.getvalue()
        self.assertIn("nachos: $4.50", out)
        self.assertIn("The final bill is $10.49", out)


class TestCountdownAndStopwatch(unittest.TestCase):
    def test_countdown_format_and_no_extra_sleep(self):
        self.assertEqual(countdown.format_seconds(3661), "01:01:01")
        buf = io.StringIO()
        with patch("builtins.input", return_value="2"), patch("countdown.time.sleep") as mock_sleep, redirect_stdout(buf):
            countdown.main()
        self.assertEqual(mock_sleep.call_count, 2)
        self.assertIn("\nTime's Up!", buf.getvalue())

    def test_stopwatch_format_time(self):
        sw = stop_watch.Stopwatch()
        self.assertEqual(sw.format_time(3661.25), "01:01:01.25")


class TestWeightConverter(unittest.TestCase):
    def test_conversions_and_negative(self):
        self.assertEqual(weight_converter.convert_weight(100, "L"), (45.359, "kgs"))
        self.assertEqual(weight_converter.convert_weight(100, "K"), (220.462, "lbs"))
        self.assertIsNone(weight_converter.convert_weight(100, "X"))

        buf = io.StringIO()
        with patch("builtins.input", return_value="-5"), redirect_stdout(buf):
            weight_converter.main()
        self.assertIn("cannot be negative", buf.getvalue())


class TestRemainingCliModules(unittest.TestCase):
    def test_slot_machine_payout(self):
        self.assertEqual(slot_machine.get_payout(["🍒", "🍒", "🍒"], 10), 30)
        self.assertEqual(slot_machine.get_payout(["🍒", "🍋", "🍒"], 10), 0)

    def test_hangman_win(self):
        buf = io.StringIO()
        with patch("hangman.random.choice", return_value="cat"), patch(
            "builtins.input", side_effect=["c", "a", "t"]
        ), redirect_stdout(buf):
            hangman.main()
        self.assertIn("You Win!", buf.getvalue())

    def test_compound_interest(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["1000", "10", "2"]), redirect_stdout(buf):
            compound_interest.main()
        self.assertIn("$1210.00", buf.getvalue())

    def test_encryption_roundtrip(self):
        buf = io.StringIO()
        with patch("builtins.input", return_value="Hello World!"), redirect_stdout(buf):
            encryption.main()
        self.assertIn("Decrypted message: Hello World!", buf.getvalue())

    def test_quiz_perfect_score(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["C", "C", "A"]), redirect_stdout(buf):
            quiz.main()
        self.assertIn("100%", buf.getvalue())

    def test_rps_quit(self):
        buf = io.StringIO()
        with patch("builtins.input", return_value="q"), redirect_stdout(buf):
            rockPaperScissor.main()
        self.assertIn("Thanks for playing", buf.getvalue())

    def test_shopping_cart(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["apple", "1.5", "q"]), redirect_stdout(buf):
            shopping_cart.main()
        self.assertIn("Total bill: 1.50", buf.getvalue())

    def test_temperature(self):
        buf = io.StringIO()
        with patch("builtins.input", side_effect=["100", "C"]), redirect_stdout(buf):
            temperature.main()
        self.assertIn("212.0°F", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
