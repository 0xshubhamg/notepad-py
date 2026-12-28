import os, tempfile, unittest
from unittest.mock import patch

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PySide6.QtWidgets import QApplication, QPlainTextEdit
import app

qt = QApplication.instance() or QApplication([])


class NotepadTest(unittest.TestCase):
    def setUp(self):
        self.window = app.AppDemo()
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, 'a.txt')
        with open(self.path, 'wb') as f:
            f.write(b'old\n')

    def read(self):
        with open(self.path, 'rb') as f:
            return f.read()

    def test_save_keeps_utf8_and_line_endings(self):
        self.window.newline = '\n'
        self.window.editor.setPlainText('café ✓\n')
        self.assertTrue(self.window.write_file(self.path))
        self.assertEqual(self.read(), 'café ✓\n'.encode('utf-8'))

    def test_open_then_save_keeps_crlf(self):
        with open(self.path, 'wb') as f:
            f.write(b'one\r\ntwo\r\n')
        with patch.object(app.QFileDialog, 'getOpenFileName', return_value=(self.path, '')):
            self.window.file_open()
        self.assertEqual(self.window.editor.toPlainText(), 'one\ntwo\n')
        self.assertTrue(self.window.file_save())
        self.assertEqual(self.read(), b'one\r\ntwo\r\n')

    def test_failed_save_keeps_old_file(self):
        self.window.editor.setPlainText('new')
        with patch.object(app.QSaveFile, 'commit', return_value=False), \
                patch.object(self.window, 'dialog_message'):
            self.assertFalse(self.window.write_file(self.path))
        self.assertEqual(self.read(), b'old\n')

    def test_wrap_toggles(self):
        mode = QPlainTextEdit.LineWrapMode
        self.window.toggle_wrap_text()
        self.assertEqual(self.window.editor.lineWrapMode(), mode.NoWrap)
        self.window.toggle_wrap_text()
        self.assertEqual(self.window.editor.lineWrapMode(), mode.WidgetWidth)

    def test_clear_can_be_undone(self):
        self.window.editor.setPlainText('hello')
        self.window.clear_content()
        self.window.editor.undo()
        self.assertEqual(self.window.editor.toPlainText(), 'hello')


if __name__ == '__main__':
    unittest.main()
