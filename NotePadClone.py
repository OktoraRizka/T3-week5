# Nama  : Oktora Rizka Arifin
# NIM   : F1D02410145
# Kelas : 6C

import sys
import os
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QLabel, 
    QMessageBox, QFileDialog, QFontDialog, 
    QDialog, QHBoxLayout, QLineEdit, QVBoxLayout, QPushButton
)
from PySide6.QtGui import QTextCursor, QAction, QIcon  
from PySide6.QtCore import Qt, QSize                  

class FindReplaceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent 
        self.setWindowTitle("Find and Replace")
        self.setFixedSize(350, 150)
        
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        # Input Find
        find_layout = QHBoxLayout()
        find_layout.addWidget(QLabel("Find:"))
        self.find_input = QLineEdit()
        find_layout.addWidget(self.find_input)
        layout.addLayout(find_layout)

        # Input Replace
        replace_layout = QHBoxLayout()
        replace_layout.addWidget(QLabel("Replace:"))
        self.replace_input = QLineEdit()
        replace_layout.addWidget(self.replace_input)
        layout.addLayout(replace_layout)

        # Tombol Aksi
        btn_layout = QHBoxLayout()
        self.btn_find = QPushButton("Find Next")
        self.btn_replace = QPushButton("Replace")
        self.btn_replace_all = QPushButton("Replace All")
        
        btn_layout.addWidget(self.btn_find)
        btn_layout.addWidget(self.btn_replace)
        btn_layout.addWidget(self.btn_replace_all)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

        # Hubungkan Sinyal
        self.btn_find.clicked.connect(self.find_text)
        self.btn_replace.clicked.connect(self.replace_text)
        self.btn_replace_all.clicked.connect(self.replace_all_text)

    def find_text(self):
        target = self.find_input.text()
        if not target:
            return
        
        found = self.parent.text_edit.find(target)
        
        if not found:
            self.parent.text_edit.moveCursor(QTextCursor.Start)
            found = self.parent.text_edit.find(target)
            
        return found

    def replace_text(self):
        cursor = self.parent.text_edit.textCursor()
        if cursor.hasSelection() and cursor.selectedText() == self.find_input.text():
            cursor.insertText(self.replace_input.text())
            self.find_text() 

    def replace_all_text(self):
        self.parent.text_edit.moveCursor(QTextCursor.Start)
        while self.find_text():
            cursor = self.parent.text_edit.textCursor()
            cursor.insertText(self.replace_input.text())

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Struktur QMainWindow")
        self.setGeometry(100, 100, 800, 600)
        
        self.current_file = None
        self.is_modified = False
        
        self.setup_central_widget()
        self.setup_menu_bar()
        self.setup_toolbars()
        self.setup_status_bar()
        self.update_title()
    
    def setup_central_widget(self):
        """Membuat central widget - area konten utama"""
        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)
        
        self.text_edit.textChanged.connect(self.on_text_changed)
        self.text_edit.textChanged.connect(self.update_status_info)
    
    def setup_menu_bar(self):
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("&File")
        
        action_new = file_menu.addAction("New")
        action_new.setShortcut("Ctrl+N")
        action_new.triggered.connect(self.new_file)

        
        action_open = file_menu.addAction("Open")
        action_open.setShortcut("Ctrl+O")
        action_open.triggered.connect(self.open_file)
        
        action_save = file_menu.addAction("Save")
        action_save.setShortcut("Ctrl+S")
        action_save.triggered.connect(self.save_file)
        
        file_menu.addSeparator()
        
        action_exit = file_menu.addAction("Exit")
        action_exit.triggered.connect(self.close)

        # Menu Edit
        edit_menu = menu_bar.addMenu("&Edit")
        
        action_undo = edit_menu.addAction("Undo")
        action_undo.setShortcut("Ctrl+Z")
        action_undo.triggered.connect(self.text_edit.undo)

        action_undo = edit_menu.addAction("Redo")
        action_undo.setShortcut("Ctrl+Shift+Z")
        action_undo.triggered.connect(self.text_edit.redo)
        edit_menu.addSeparator()
        
        action_cut = edit_menu.addAction("Cut")
        action_cut.setShortcut("Ctrl+X")
        action_cut.triggered.connect(self.text_edit.cut)


        action_copy = edit_menu.addAction("Copy")
        action_copy.setShortcut("Ctrl+C")
        action_copy.triggered.connect(self.text_edit.copy)

        action_paste = edit_menu.addAction("Paste")
        action_paste.setShortcut("Ctrl+P")
        action_paste.triggered.connect(self.text_edit.paste)

        edit_menu.addSeparator()


        action_select_all = edit_menu.addAction("Select All")
        action_select_all.setShortcut("Ctrl+A")
        action_select_all.triggered.connect(self.text_edit.selectAll)

        # Format Menu
        format_menu = menu_bar.addMenu("&Format")   
    
        format_menu.addAction("Font Dialog").triggered.connect(self.font_change)

        self.wrap_action = format_menu.addAction("Word Wrap")
        self.wrap_action.setCheckable(True)
        self.wrap_action.setChecked(True)
    
        self.wrap_action.triggered.connect(self.toggle_word_wrap)

        # Help Menu
        help_menu = menu_bar.addMenu("&Help")



    def setup_toolbars(self):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        icons_dir = os.path.join(script_dir, "icons")

  
        file_toolbar = self.addToolBar("File")
        file_toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        file_toolbar.setIconSize(QSize(18, 18)) 

        # Action New
        icon_new = QIcon(os.path.join(icons_dir, "file.PNG"))
        self.action_new = QAction(icon_new, "New", self)
        self.action_new.triggered.connect(self.new_file)
        file_toolbar.addAction(self.action_new)

        # Action Open
        icon_open = QIcon(os.path.join(icons_dir, "open.PNG"))
        self.action_open = QAction(icon_open, "Open", self)
        self.action_open.triggered.connect(self.open_file)
        file_toolbar.addAction(self.action_open)

        # Action Save
        icon_save = QIcon(os.path.join(icons_dir, "save.PNG"))
        self.action_save = QAction(icon_save, "Save", self)
        self.action_save.triggered.connect(self.save_file)
        file_toolbar.addAction(self.action_save)

        file_toolbar.addSeparator()

        # 3. TOOLBAR EDIT
        edit_toolbar = self.addToolBar("Edit")
        edit_toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        edit_toolbar.setIconSize(QSize(18, 18))

        # Action Cut
        icon_cut = QIcon(os.path.join(icons_dir, "cut.PNG"))
        self.action_cut = QAction(icon_cut, "Cut", self)
        self.action_cut.triggered.connect(self.text_edit.cut)
        edit_toolbar.addAction(self.action_cut)

        # Action Copy
        icon_copy = QIcon(os.path.join(icons_dir, "copy.PNG"))
        self.action_copy = QAction(icon_copy, "Copy", self)
        self.action_copy.triggered.connect(self.text_edit.copy)
        edit_toolbar.addAction(self.action_copy)

        # Action Paste
        icon_paste = QIcon(os.path.join(icons_dir, "paste.PNG"))
        self.action_paste = QAction(icon_paste, "Paste", self)
        self.action_paste.triggered.connect(self.text_edit.paste)
        edit_toolbar.addAction(self.action_paste)

        file_toolbar.addSeparator()

        # 4. TOOLBAR SEARCH (FIND)
        search_toolbar = self.addToolBar("Search")
        search_toolbar.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        search_toolbar.setIconSize(QSize(18, 18))

        icon_find = QIcon(os.path.join(icons_dir, "search.PNG"))
        self.action_find = QAction(icon_find, "Find", self)
        self.action_find.setShortcut("Ctrl+F")
        self.action_find.triggered.connect(self.show_find_replace)
        search_toolbar.addAction(self.action_find)
    
    def setup_status_bar(self):
        self.stats_label = QLabel("Baris: 1 | Karakter: 0")
        self.stats_label2 = QLabel("UTF-8 | Word Wrap: ON")
        self.statusBar().addWidget(self.stats_label)
        self.statusBar().addPermanentWidget(self.stats_label2)



    def update_status_info(self):
        teks = self.text_edit.toPlainText()
        jumlah_karakter = len(teks)
        
        jumlah_baris = self.text_edit.document().blockCount()
        
        if jumlah_karakter == 0:
            jumlah_baris = 1
            
        # 3. Update Tampilan
        self.stats_label.setText(f"Baris: {jumlah_baris} | Karakter: {jumlah_karakter}")
        # ===== FILE OPERATIONS =====
    
    def new_file(self):
        """Membuat file baru"""
        # Cek dulu apakah ada perubahan yang belum disimpan
        if self.maybe_save():
            self.text_edit.clear()
            self.current_file = None
            self.is_modified = False
            self.update_title()
    
    def open_file(self):
        """Membuka file yang sudah ada"""
        # Cek dulu apakah ada perubahan yang belum disimpan
        if self.maybe_save():
            file_path, _ = QFileDialog.getOpenFileName(
                self,
                "Open File",
                "",
                "Text Files (*.txt);;Python Files (*.py);;All Files (*)"
            )
            
            if file_path:
                self.load_file(file_path)
    
    def load_file(self, file_path):
        """Load file ke text editor"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            self.text_edit.setPlainText(content)
            self.current_file = file_path
            self.is_modified = False
            self.update_title()
        
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Cannot open file:\n{str(e)}"
            )
    
    def save_file(self):
        """Menyimpan file"""
        if self.current_file:
            # Jika sudah ada file, simpan langsung
            self.write_file(self.current_file)
        else:
            # Jika belum ada file, tampilkan Save As
            self.save_file_as()
    
    def save_file_as(self):
        """Menyimpan file dengan nama baru"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save File",
            self.current_file or "untitled.txt",
            "Text Files (*.txt);;Python Files (*.py);;All Files (*)"
        )
        
        if file_path:
            self.write_file(file_path)
    
    def write_file(self, file_path):
        """Menulis konten ke file"""
        try:
            content = self.text_edit.toPlainText()
            
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            
            self.current_file = file_path
            self.is_modified = False
            self.update_title()
        
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Cannot save file:\n{str(e)}"
            )
    
    # ===== HELPER METHODS =====
    
    def maybe_save(self):
        """
        Cek apakah perlu menyimpan perubahan.
        Return True jika boleh melanjutkan (sudah disimpan/discard).
        Return False jika user memilih Cancel.
        """
        if not self.is_modified:
            return True
        
        reply = QMessageBox.question(
            self,
            "Unsaved Changes",
            "Document has been modified.\nDo you want to save changes?",
            QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel,
            QMessageBox.Save
        )
        
        if reply == QMessageBox.Save:
            self.save_file()
            # Return True hanya jika berhasil disimpan
            return not self.is_modified
        elif reply == QMessageBox.Discard:
            return True
        else:  # Cancel
            return False
    
    def on_text_changed(self):
        """Handler saat text berubah"""
        self.is_modified = True
        self.update_title()
    
    def update_title(self):
        """Update window title dengan nama file dan status modified"""
        if self.current_file:
            filename = os.path.basename(self.current_file)
        else:
            filename = "Untitled"
        
        # cek jika ada perubahan
        modified_marker = " *" if self.is_modified else ""
        self.setWindowTitle(f"{filename}{modified_marker} - Text Editor")
    
    def closeEvent(self, event):
        """Override closeEvent untuk konfirmasi sebelum tutup"""
        if self.maybe_save():
            event.accept()
        else:
            event.ignore()

    def font_change(self):
        current_font = self.text_edit.currentFont()
        ok, font = QFontDialog.getFont(current_font, self, "pilih font")

        if ok:
            self.text_edit.setFont(font)

    def toggle_word_wrap(self):
        if self.wrap_action.isChecked():
            self.text_edit.setLineWrapMode(QTextEdit.WidgetWidth)
            self.stats_label2.setText("UTF-8 | Word Wrap: ON")
            
        else:
            self.text_edit.setLineWrapMode(QTextEdit.NoWrap)
            self.stats_label2.setText("UTF-8 | Word Wrap: OFF")
    def show_find_replace(self):
        # Membuat instance dialog
        self.find_dialog = FindReplaceDialog(self) 
        self.find_dialog.show()

def load_stylesheet(app):
    # Mencari lokasi file .py ini berada
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Menggabungkannya dengan nama file qss
    qss_path = os.path.join(script_dir, "style.qss")
    
    try:
        if os.path.exists(qss_path):
            with open(qss_path, "r") as f:
                app.setStyleSheet(f.read())
            print(f"Berhasil memuat: {qss_path}")
        else:
            print(f"Peringatan: File TIDAK ditemukan di {qss_path}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    load_stylesheet(app)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())