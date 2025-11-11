import TkEasyGUI as eg

window = eg.Window(
    title = "格言を表示するアプリ",
    layout = [[eg.Text("以下のボタンを押してださい")],
    [eg.Button("格言を表示")]])

# イベントループを開始
while window.is_alive():
    event, _ = window.read()
    if event == "格言を表示":
        eg.popup("表示されたよ")
window.close()
