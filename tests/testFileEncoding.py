# coding: utf-8
import io
import os
import shutil
import tempfile
import unittest

from thulac import thulac


class EchoSegmenter(thulac):
    """Exercise file handling without requiring the model or native library."""

    def __init__(self):
        pass

    def cut(self, line, text=False):
        return line if text else []

    fast_cut = cut


class FileEncodingTest(unittest.TestCase):
    def test_utf8_files(self):
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory)
        source = os.path.join(directory, 'input.txt')
        target = os.path.join(directory, 'output.txt')
        segmenter = EchoSegmenter()
        with io.open(source, 'w', encoding='utf-8') as stream:
            stream.write(u'中文分词。')
        for cut_file in (segmenter.cut_f, segmenter.fast_cut_f):
            cut_file(source, target)
            with io.open(target, encoding='utf-8') as stream:
                self.assertEqual(stream.read(), u'中文分词。\n')
