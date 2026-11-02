class WhatsApp1:
    def sendmessage(self):
        print('its shows single tick')

class WhatsApp2(WhatsApp1):
    def sendmessage(self):
        return super().sendmessage()
        print("its shows double tick if the user has opened whatsapp")

    def share(self):
        print('version 2 allows sharing only IMAGES')

class WhatsApp3(WhatsApp2):
    def sendmessage(self):
        return super().sendmessage()
        print('its shows blue tick if message is read')

    def share(self):
        super().share()
        print('allows sharing videos')

w3 = WhatsApp3()
w3.sendmessage()
w3.share()