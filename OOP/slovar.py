class MyDict(dict):
    def get(self, key,defaut=None):
        if key in self:
            return self[key]
        else:
            return 0
    
if __name__ == "__main__":
    mydict = MyDict({"А": 21312, "Б": 234, "В": 789, "Г": 4564, "Д": 213, "Е": 1, "Ё": 90, "Ж": 40, "З": 2, "И": 123})
    print(f"значение по А ключу:{mydict.get("А")}")
    print(f"значение по Р ключу:{mydict.get("Р")}")
    print(f"значение по В ключу:{mydict.get("В")}")
    print(f"значение по И ключу:{mydict.get("И")}")
    print(f"значение по Щ ключу:{mydict.get("Щ")}")
    print(f"значение по Д ключу:{mydict.get("Д")}")
    print(f"значение по З ключу:{mydict.get("З")}")
    print(f"значение по Г ключу:{mydict.get("Г")}")