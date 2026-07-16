#!/usr/bin/env python
import unittest
from xml.etree import ElementTree as ET
from unittest.mock import patch

import qrfactory
import test_vars


class TestQRFactoryMethods(unittest.TestCase):
    def assertXmlEqual(self, expected, actual):
        self.assertEqual(ET.canonicalize(expected), ET.canonicalize(actual))

    def test_build_logo(self):
        '''Test ouput with only logo data'''
        qr = qrfactory.QRFactory()
        qr.build_logo(test_vars.logo)
        self.assertEqual(None, qr.output_qr()) # no ouput if only a logo input

    def test_default_fortune_is_plain_text(self):
        '''Test the default fortune helper returns text, not a URL'''
        with patch.object(qrfactory.random, 'choice', return_value=qrfactory.FORTUNES[0]):
            fortune = qrfactory.fortune_of_the_day()
        self.assertIsInstance(fortune, str)
        self.assertNotEqual('term.io', fortune)
        self.assertTrue(fortune.strip())

    def test_build_qr(self):
        '''Test output with only qr data'''
        qr = qrfactory.QRFactory()
        qr.build_qrcode("asdfasdfas", "red", "yellow", 5)
        self.assertXmlEqual(test_vars.test_qr_full, qr.output_qr())

    def test_width_height_only_logo(self):
        '''Test that width/height-only SVGs are accepted as logos'''
        qr = qrfactory.QRFactory()
        qr.build_qrcode("asdfasdfas")
        qr.build_logo(test_vars.width_height_only_logo)
        output = qr.output_qr()
        self.assertIsInstance(output, str)
        self.assertIsNotNone(output)
        self.assertIn('purple', output)

    def test_logo_first(self):
        '''Test with inputting logo first'''
        qr = qrfactory.QRFactory()
        qr.build_logo(test_vars.logo)
        qr.build_qrcode("asdfasdfas")
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())

    def test_qr_first(self):
        '''Test with inputing qr data first'''
        qr = qrfactory.QRFactory()
        qr.build_qrcode("asdfasdfas")
        qr.build_logo(test_vars.logo)
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())

    def test_data_on_instantiation(self):
        '''Test with inputing data with instantiation of object'''
        qr = qrfactory.QRFactory(test_vars.logo, "asdfasdfas", "red", "yellow", 5)
        self.assertXmlEqual(test_vars.test_qr_and_logo_full, qr.output_qr())

    def test_overwritten_logo(self):
        '''Test Overwritting logo'''
        qr = qrfactory.QRFactory()
        qr.build_logo(test_vars.alt_logo)
        qr.build_qrcode("asdfasdfas")
        qr.build_logo(test_vars.logo)
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())

    def test_overwritten_qr(self):
        '''Test Overwritting qr data'''
        qr = qrfactory.QRFactory()
        qr.build_qrcode("qwerqwerrweqrqwer")
        qr.build_logo(test_vars.logo)
        qr.build_qrcode("asdfasdfas")
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())

    def test_multiple_outputs_inputs(self):
        '''Test that multiple outputs and inputs don't change the result'''
        # Maybe went overboard with this one because of bug in svgutils -_-
        qr = qrfactory.QRFactory()
        qr.build_logo(test_vars.logo)
        qr.build_qrcode("asdfasdfas")
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())
        qr.build_qrcode("asdfasdfas")
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())
        qr.build_logo(test_vars.logo)
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())
        qr.build_qrcode("asdfasdfas")
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())
        qr.build_logo(test_vars.logo)
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())
        qr.build_logo(test_vars.logo)
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())
        self.assertXmlEqual(test_vars.test_qr_and_logo, qr.output_qr())

if __name__ == '__main__':
    suite = unittest.TestLoader().loadTestsFromTestCase(TestQRFactoryMethods)
    unittest.TextTestRunner().run(suite)
