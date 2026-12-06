#start to create smart notes app
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QListWidget, QLineEdit, QTextEdit, QInputDialog, QHBoxLayout, QVBoxLayout, QFormLayout

#json as a module
import json

app = QApplication([])

#==================
#application window
notes_win = QWidget()
notes_win.setWindowTitle('Smart Notes')
notes_win.resize(900, 600)

#to show list of note
list_notes = QListWidget()
list_notes_label = QLabel('List of notes')

#buttons for list of notes
button_note_create = QPushButton('Create note')
button_note_del = QPushButton('Delete note')
button_note_save = QPushButton('Save note')

#list of tag and to enter tag
field_tag = QLineEdit('')
field_tag.setPlaceholderText('Enter tag...')
field_text = QTextEdit() #the tag to add to main note

#buttons list of tag
button_tag_add = QPushButton('Add to note')
button_tag_del = QPushButton('Untag from notes')
button_tag_search = QPushButton('Search note by tag')

list_tags = QListWidget()
list_tags_label = QLabel('List of tags')

#arrange layout
#==============
#list of notes
layout_notes = QHBoxLayout()
col_1 = QVBoxLayout()
col_1.addWidget(field_text)

col_2 = QVBoxLayout()
col_2.addWidget(list_notes_label)
col_2.addWidget(list_notes)

row_1 = QHBoxLayout()
row_1.addWidget(button_note_create)
row_1.addWidget(button_note_del)

row_2 = QHBoxLayout()
row_2.addWidget(button_note_save)
col_2.addLayout(row_1)
col_2.addLayout(row_2)

#list of tags
col_2.addWidget(list_notes_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)

row_3 = QHBoxLayout()
row_3.addWidget(button_tag_add)
row_3.addWidget(button_tag_del)

row_4 = QHBoxLayout()
row_4.addWidget(button_tag_search)

col_2.addLayout(row_3)
col_2.addLayout(row_4)

#gap between collums
layout_notes.addLayout(col_1, stretch = 2)
layout_notes.addLayout(col_2, stretch = 1)
notes_win.setLayout(layout_notes)

#function note
#=============
#to add
def add_note():
    note_name, ok = QInputDialog.getText(notes_win, 'Add note', 'Note name:')
    if ok and note_name != '':
        notes[note_name] = {'text' : '', 'tags' : []}
        list_notes.addItem(note_name)
        list_tags.addItems(notes[note_name]['tags'])
        print(notes)

#to show
def show_note():
    key = list_notes.selectedItems()[0].text()
    print(key)

    field_text.setText(notes[key]['text'])

    list_tags.clear()
    list_tags.addItems(notes[key]['tags'])

#to save 
def save_note():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        notes[key]['text'] = field_text.toPlainText()
        with open('notes_data.json', 'w') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii=False)
        print(notes)
    else:
        print('Note to save is not selected!')

#to delete
def del_note():
    if list_notes.selectedItem():
        key = list_notes.selectedItems()[0].text()
        del notes[key]
        list_notes.clear()
        list_tags.clear()
        field_text.clear()
        list_notes.addItems(notes)
        with open('notes_data.json', 'w') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii=False)
        print(notes)
    else:
        print('Note to delete is not selected!')
        
#to add tag
def add_tag():
    if list_notes.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = field_tag.text()
        if not tag in notes[key]['tags']:
            notes[key]['tags'].append(tag)
            list_tags.addItem(tag)
            field_tag.clear()
        with open('notes_data.json', 'w') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii=False)
        print(notes)
    else:
        print('Note to add a tag is not selected!')

#to del tag
def del_tag():
    if list_tags.selectedItems():
        key = list_notes.selectedItems()[0].text()
        tag = list_tags.selectedItems()[0].text()
        notes[key]['tags'.remove(tag)]
        list_tags.clear()
        list_tags.addItems(notes[key]['tags'])
        with open('notes_data.json', 'w') as file:
            json.dump(notes, file, sort_keys=True, ensure_ascii=False)
    else:
        print('Tag to delete is not selected!')

#search tag
def search_tag():
    print(button_tag_search. text())
    tag = field_tag.text()
    if button_tag_search.text() == 'Search notes by tag' and tag:
        print(tag)
        notes_filtered = {} #notes with highlighted tag will be here
        for note in notes:
            if tag in noyes[note]['tags']:
                notes_filtered[note]=notes[note]
        button_tag_search.setText('Reset search')
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes_filtered)
        print(button_tag_search.text())

    elif button_tag_search.text() == 'Reset search':
        field_tag.clear()
        list_notes.clear()
        list_tags.clear()
        list_notes.addItems(notes)
        button_tag_search.setText('Search notes by tag')
        print(button_tag_search.text())

    else:
        pass
#======================
#connect event handling
#notes
button_note_create.clicked.connect(add_note)
list_notes.itemClicked.connect(show_note)
button_note_save.clicked.connect(save_note)
button_note_del.clicked.connect(del_note)

#tags
button_tag_add.clicked.connect(add_tag)
button_tag_del.clicked.connect(del_tag)
button_tag_search.clicked.connect(search_tag)

#to run the app
notes_win.show()
   #to run the json module
with open('notes_data.json', 'r') as file:
    notes = json.load(file)
list_notes.addItems(notes)
app.exec()
