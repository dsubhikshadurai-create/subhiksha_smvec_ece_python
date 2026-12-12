class camera:
    def picture(self):
        print("super quality")
class musicplayer:
    def music(self):
        print("Play music")
class mobile(camera,musicplayer):
    def display(self):
        print("use mobile")
s1=mobile()
s1.display()
s1.picture()
s1.music()
