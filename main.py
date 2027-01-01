kivy.app 가져오기 앱에서
kivy.uix.boxlayout에서 BoxLayout 가져오기
kivy.uix.button 가져오기 버튼에서
kivy.uix.label 가져오기 라벨에서
kivy.uix.textinput에서 TextInput 가져오기
kiv.clock 가져오기 시계에서


클래스 낚시 매크로앱(앱):
 def 빌드(자체):
 셀프.런닝 = 거짓
 self.catch_count = 0
 self.sell_target = 15
 self.state = "IDLE"

 레이아웃 = BoxLayout(방향="수직", 패딩=20, 간격=15)

 self.status_label = Label(
 텍스트=
