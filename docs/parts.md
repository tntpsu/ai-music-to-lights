# Parts and purchase sources

These are the product identities and sellers recorded for the reference build.
Purchase records were checked privately; receipts and customer details are not
included. Links identify the products or vendors, not current stock, prices, or
guaranteed compatibility. Public listings were checked December 16, 2026.

## Existing build

| Part | Where it was purchased | What is verified |
| --- | --- | --- |
| QuinLED Dig-Quad, preassembled, LAN option | [Gilbert Engineering USA](https://gilbertengineeringusa.com/products/quinled-dig-quad-diy-v3-pre-assembledquinled-dig-quad-diy-v3) | A receipt identifies the “DIY v3 (Pre-Assembled) – LAN Board” variant. Two Dig-Quad controllers are used; the receipt establishes the source of one. Verify the actual PCB revision before following a pinout. |
| 12V WS2811 resistor pixels, 100-count square nodes, black wire, about 4-inch spacing, xConnect | [Wally's Lights](https://wallyslights.com/products/12v-ws2811-pixel-100ct-4-spacing-string-square-node-black-wire-with-xconnect-connector) | Purchased pixel type. Installed counts belong in the scene map; purchase quantities do not establish them. |
| 3-core xConnect extensions, 10 ft and 25 ft | [Wally's Lights](https://wallyslights.com/) | Both lengths appear in purchase records. Cable length alone does not establish a reliable data run. |
| Female xConnect pigtails, 20-inch, 10-pack | [Pixel Now](https://pixel-now.com/) | Purchased variant. The vendor's current [cable catalog](https://pixel-now.com/collections/cords-extensions) may change. |
| Mean Well LRS-350-12, 12V, 29A, 350W supply | [RGB 2 Go](https://rgb2go.com/collections/accessories/products/meanwell-12v-30a-350w-power-supply) | One purchased supply is confirmed. This is a component identity, not a power budget for an entire display. |
| Raspberry Pi player | Model and seller to confirm | Used for synchronized playback; the current unit has an analog headphone output. Choose an audio interface supported by your particular Pi. |
| FM transmitter, Ethernet switch, controller enclosures, Pi supply and storage | Models and sellers to confirm | Used roles are known; exact purchased products are not established here. |

See the [official Dig-Quad documentation](https://quinled.info/quinled-dig-quad/)
for the board, and [Wally's connector guide](https://wallyslights.com/pages/pigtail-end-types)
for connector families. xConnect and other three-pin shells are not interchangeable
just because they look similar.

## Center-tree experiment

| Part | Source | Status |
| --- | --- | --- |
| Holiday Living 9-foot RGB tree with light effects, model NL26126, item 8251655 | [Lowe's product page](https://www.lowes.com/pd/Holiday-Living-108-in-Freestanding-Christmas-tree-Light-with-Multicolor-LED-Lights/5018260357) | Purchased, photographed, and modeled as a concept. Conversion into the synchronized show is not yet verified. |
| Original tree controller | Supplied with the tree | Label: XS-M600. No confirmed WLED-compatible pixel protocol yet. |
| Original tree power adapter | Supplied with the tree | Label: RICO RKPO-UL0505000IP44-4, 5V DC, 5A, 25W. This tree must not receive the existing pixels' 12V supply. |
| ALITOVE xConnect male/female pigtail pairs | [Amazon listing](https://www.amazon.com/dp/B0DNB8CMTW) | Discussed for the conversion; accessories were reported ordered. Exact delivered variant and fit remain to be checked. |
| Matching xConnect extension | [Amazon listing](https://www.amazon.com/dp/B0D6VVTSRT) | Discussed/ordered for the prototype; not established as installed or tested. |
| Wirefy adhesive-lined heat-shrink crimp butt connectors | [Amazon listing](https://www.amazon.com/dp/B01DOTB0XE) | Discussed/ordered for splices. Select a connector rated for both actual wire sizes. |

The [tree manual](https://pdf.lowes.com/productdocuments/ef23a015-469c-427e-b2c0-3cf9d2545e9d/96044090.pdf)
describes 24 vertical strings and a star. It does not establish an addressable
pixel protocol, wire order, or verified pixel count for a replacement controller.
Three wires and a 5V label are useful clues, not proof of WS2811/WS2812 compatibility.

The conversion needs a verified protocol, polarity, data direction, count, and
power plan before a controller configuration can be called tested. Keep its
5V positive supply separate from a 12V positive bus. An appropriate data/common
ground connection can be designed after the electrical interface is identified.
Do not connect two controller data outputs together.

For weather-resistant splices, use a correctly sized, fully sealed splice system,
strain relief, and the intended outdoor enclosure/connector seals. Heat-shrink
alone does not make an entire controller assembly weatherproof. The thin tree
wire and heavier pigtail may require a different size transition than expected.

Product and vendor names identify the build; they do not imply sponsorship.
