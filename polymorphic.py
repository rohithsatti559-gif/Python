class Animal:
    def make_sound(self):
        print("Some generic animal sound.")
        class dog(Animal):
            def make_sound(self):
                print("woofl")
                class Cat(Animal):
                    def make_sound(self):
                        print("Meowl")
                        class Bird(Animal):
                            def make_sound(self):
                                print("tweet")
                                #polymorphic behaviour
                                animals = [dog(),Cat(),Bird()]
                                for animal in animals:
                                    animal.make_sound()
