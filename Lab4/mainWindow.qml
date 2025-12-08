import QtQuick 2.0
import QtQuick.Window 2.3
import QtQuick.Controls 2.5
import "."  // Импорт локальных QML компонентов

Window {
    id: root
    visible: true
    width: 1200
    height: 1000
    title: "Paint! - Autosave: OFF"

    // Свойство для хранения текущего состояния автосохранения
    property bool autosaveEnabled: false

    Connections {
        target: _backend
        // Сигнал для запроса изображения canvas
        onRequestCanvasImage: {
            console.log("Backend requested canvas image")
            // Сохраняем canvas в data URL
            var imageData = canvas.toDataURL("image/png")
            // Отправляем данные в backend
            _backend.save_canvas_image(imageData)
        }
        // Сигнал о завершении сохранения
        onSaveComplete: {
            console.log("Save complete: " + filepath + ", success: " + success)
            if (success) {
                saveStatus.text = "Saved: " + filepath.split("/").pop()
                saveStatus.color = "green"
            } else {
                saveStatus.text = "Save failed!"
                saveStatus.color = "red"
            }
            
            // Сбрасываем статус через 3 секунды
            resetSaveStatusTimer.start()
        }
    }

    Timer {
        id: resetSaveStatusTimer
        interval: 3000
        onTriggered: {
            saveStatus.text = autosaveEnabled ? "Autosave: ON" : "Autosave: OFF"
            saveStatus.color = autosaveEnabled ? "green" : "gray"
        }
    }

    // Панель управления автосохранением
    Rectangle {
        id: controlPanel
        width: parent.width
        height: 60
        color: "#333333"
        
        Row {
            anchors.centerIn: parent
            spacing: 10
            
            Button {
                text: autosaveEnabled ? "Stop Autosave" : "Start Autosave"
                onClicked: {
                    if (autosaveEnabled) {
                        _backend.stop_autosave()
                        autosaveEnabled = false
                    } else {
                        _backend.start_autosave()
                        autosaveEnabled = true
                    }
                    root.title = "Paint! - Autosave: " + (autosaveEnabled ? "ON" : "OFF")
                    saveStatus.text = autosaveEnabled ? "Autosave: ON" : "Autosave: OFF"
                    saveStatus.color = autosaveEnabled ? "green" : "gray"
                }
            }
            
            Button {
                text: "Save Now"
                onClicked: _backend.save_now()
            }
            
            ComboBox {
                id: intervalComboBox
                width: 150
                model: ["30 seconds", "1 minute", "5 minutes", "10 minutes"]
                currentIndex: 0
                onActivated: {
                    var intervals = [30000, 60000, 300000, 600000]
                    _backend.set_autosave_interval(intervals[currentIndex])
                }
            }
            
            Button {
                text: "Clear Canvas"
                onClicked: {
                    canvas.clearCanvas()
                }
            }
            
            Button {
                text: "Show History"
                onClicked: {
                    var history = JSON.parse(_backend.get_save_history())
                    if (history.length > 0) {
                        var msg = "Last " + Math.min(5, history.length) + " saves:\n"
                        for (var i = Math.max(0, history.length - 5); i < history.length; i++) {
                            var item = history[i]
                            var time = new Date(item.timestamp).toLocaleTimeString()
                            msg += time + " - " + item.filename + "\n"
                        }
                        historyDialog.text = msg
                        historyDialog.open()
                    } else {
                        historyDialog.text = "No save history"
                        historyDialog.open()
                    }
                }
            }
        }
        
        Text {
            id: saveStatus
            anchors {
                right: parent.right
                rightMargin: 10
                verticalCenter: parent.verticalCenter
            }
            text: "Autosave: OFF"
            color: "gray"
            font.pixelSize: 14
        }
    }

    Rectangle {
        id: tools
        width: parent.width
        height: 150
        color: "#545454"
        anchors.top: controlPanel.bottom

        property color paintColor: "#33B5E5"
        property int thickness: 1
        property int spacing: 4

        Column {
            spacing: tools.spacing
            anchors.centerIn: parent

            Row {
                spacing: tools.spacing
                anchors.horizontalCenter: parent.horizontalCenter

                Repeater {
                    model: ["#33B5E5", "#99CC00", "#FFBB33", "#FF4444"]
                    Square {
                        active: tools.paintColor === color
                        color: modelData
                        onClicked: tools.paintColor = color
                    }
                }
            }

            Row {
                spacing: tools.spacing
                anchors.horizontalCenter: parent.horizontalCenter

                Repeater {
                    model: [1,2,3,4,5]

                    Circle {
                        id: circle
                        active: tools.thickness === thickness
                        thickness: modelData
                        text: thickness
                        onClicked: tools.thickness = thickness
                    }
                }
            }
        }
    }

    Canvas {
        id: canvas
        anchors {
            left: parent.left
            right: parent.right
            top: tools.bottom
            bottom: parent.bottom
            margins: 8
        }

        property real lastX
        property real lastY
        property color color: tools.paintColor

        onPaint: {
            var ctx = getContext("2d")
            ctx.lineWidth = tools.thickness
            ctx.strokeStyle = canvas.color
            ctx.beginPath()
            ctx.moveTo(lastX, lastY)

            lastX = paint_area.mouseX
            lastY = paint_area.mouseY

            ctx.lineTo(lastX, lastY)
            ctx.stroke()
        }

        MouseArea {
            id: paint_area
            anchors.fill: parent

            onPressed: {
                canvas.lastX = mouseX
                canvas.lastY = mouseY
            }

            onPositionChanged: {
                canvas.requestPaint()
            }
        }
    }

    // Диалог для отображения истории
    Dialog {
        id: historyDialog
        title: "Save History"
        width: 400
        height: 300
        modal: true
        standardButtons: Dialog.Ok | Dialog.Cancel
        
        contentItem: ScrollView {
            TextArea {
                id: historyText
                text: historyDialog.text
                wrapMode: Text.WordWrap
                font.pixelSize: 12
                readOnly: true
            }
        }
        
        onAccepted: {
            console.log("History dialog closed")
        }
        
        onRejected: {
            console.log("History dialog cancelled")
        }
    }
}