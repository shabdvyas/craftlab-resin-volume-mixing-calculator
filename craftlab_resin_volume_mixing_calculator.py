#!/usr/bin/env python3
"""
CraftLab Resin Volume & Mixing Calculator
Volume for common moulds, resin/hardener split, pigment and layer plan.
Author: Shabd Vyas
"""
import math
from dataclasses import dataclass


@dataclass
class MixRatio:
    resin_parts: float = 2.0
    hardener_parts: float = 1.0

    @property
    def total_parts(self):
        return self.resin_parts + self.hardener_parts

    def split(self, total_ml):
        resin = total_ml * self.resin_parts / self.total_parts
        return resin, total_ml - resin


def rectangular_volume_ml(length_cm, width_cm, depth_cm):
    return length_cm * width_cm * depth_cm  # 1 cm^3 = 1 ml


def cylindrical_volume_ml(diameter_cm, depth_cm):
    return math.pi * (diameter_cm / 2) ** 2 * depth_cm


def sphere_volume_ml(diameter_cm):
    return 4 / 3 * math.pi * (diameter_cm / 2) ** 3


def ring_volume_ml(outer_d_cm, inner_d_cm, depth_cm):
    return cylindrical_volume_ml(outer_d_cm, depth_cm) \
        - cylindrical_volume_ml(inner_d_cm, depth_cm)


def weight_grams(volume_ml, density_g_per_ml=1.10):
    return volume_ml * density_g_per_ml


def pigment_drops(volume_ml, drops_per_100ml=6):
    return math.ceil(volume_ml / 100 * drops_per_100ml)


def layer_plan(depth_cm, max_pour_cm=1.0):
    """Deep pours overheat; split into layers and return each depth."""
    layers = math.ceil(depth_cm / max_pour_cm)
    return [round(depth_cm / layers, 2)] * layers


def batch_cost(volume_ml, price_per_litre_inr=900, waste=0.08):
    return volume_ml * (1 + waste) / 1000 * price_per_litre_inr


def mould_report(name, volume_ml, ratio, depth_cm):
    resin, hardener = ratio.split(volume_ml)
    print(f"{name}: {volume_ml:.1f} ml total "
          f"({weight_grams(volume_ml):.0f} g)")
    print(f"   Resin (A): {resin:.1f} ml | Hardener (B): {hardener:.1f} ml")
    print(f"   Pigment: ~{pigment_drops(volume_ml)} drops | "
          f"Layers: {layer_plan(depth_cm)} cm | Cost: Rs {batch_cost(volume_ml):.0f}")


def demo():
    ratio = MixRatio(2, 1)
    print("=== CraftLab Resin Volume & Mixing Calculator ===")
    print(f"Mix ratio {ratio.resin_parts:.0f}:{ratio.hardener_parts:.0f} "
          "(always follow your resin brand label)\n")
    mould_report("Coaster 10 cm dia x 1 cm", cylindrical_volume_ml(10, 1), ratio, 1)
    mould_report("Tray 25 x 15 x 2 cm", rectangular_volume_ml(25, 15, 2), ratio, 2)
    mould_report("Bangle 7/5.8 cm dia x 1.2 cm", ring_volume_ml(7, 5.8, 1.2), ratio, 1.2)
    mould_report("Sphere 6 cm dia", sphere_volume_ml(6), ratio, 6)
    total = (cylindrical_volume_ml(10, 1) * 4
             + rectangular_volume_ml(25, 15, 2))
    resin, hardener = ratio.split(total)
    print(f"\nSet of 4 coasters + 1 tray: {total:.0f} ml "
          f"(A {resin:.0f} ml + B {hardener:.0f} ml), "
          f"Rs {batch_cost(total):.0f} with 8% waste")
    print("Safety: gloves, ventilation, measure by volume or weight per label,")
    print("never exceed the brand max pour depth - resin exotherm can crack/scorch.")


if __name__ == "__main__":
    demo()
