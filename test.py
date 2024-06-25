import os
import shutil
import unittest
from handlers import FileNameDatabase, encrypt, decrypt, guid

class Init(unittest.TestCase):
    def tearDown(self):
        os.remove("dummy.txt")
        shutil.rmtree('encrypted_files')
        shutil.rmtree('decrypted_files')
        os.remove("test_toc.db")
class TestUtils(unittest.TestCase):
    def test(self):
        result = guid()
        self.assertIsNotNone(result)

class TestDB(unittest.TestCase):
    def setUp(self):
        self.db = FileNameDatabase("sqlite:///test_toc.db")

    def test_db(self):
        self.db.add_file("hello.txt")
        files = self.db.list_files()
        self.assertIsNotNone(files)
        self.db.delete_file("hello.txt")
        files = self.db.list_files()
        self.assertIsNotNone(files)


class TestEncryption(unittest.TestCase):
    def setUp(self):
        if not os.path.exists("encrypted_files/"):
            os.makedirs("encrypted_files/")
        if not os.path.exists("decrypted_files/"):
            os.makedirs("decrypted_files/")
        with open("dummy.txt", "w") as f:
            f.write("hello\nhola\nkonnichiwa\nbonjour\nguten tag")
        self.file_path = 'dummy.txt'
        self.password = '1234'
        self.wrong_password = "12"
        self.db = FileNameDatabase("sqlite:///test_toc.db")

    def test_encrypt(self):
        encrypt(self.file_path, self.password)
        files = self.db.list_files()
        self.assertIsNotNone(files)
        decrypt(self.file_path, self.password)
        with open(self.file_path, "r") as f:
            content = f.read()
        self.assertEqual(content, "hello\nhola\nkonnichiwa\nbonjour\nguten tag")
   
if __name__ == '__main__':
    unittest.main()
