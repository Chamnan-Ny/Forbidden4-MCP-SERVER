---
id: challenge-ios-serialisation-and-encoding-8e3d21
name: ios serialisation and encoding
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Code and more information in https://mas.owasp.org/MASTG/iOS/0x06h-Testing-Platfo
category: web
triggers: [ios serialisation and encoding, xxe, unknown, ios, serialisation, encoding]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-28a35e0a7e31
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ios serialisation and encoding

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-28a35e0a7e31.json` (`TECH-280424A22E39E474`)
**Source validation:** `imported`

## When to use

- ios serialisation and encoding
- xxe
- Unknown

## Steps

### 1. **`NSCoding`** Implementation

To implement NSCoding, a class must inherit from NSObject or be marked as @objc. This protocol mandates the implementation of two methods for encoding and decoding instance variables:

```bash
class CustomPoint: NSObject, NSCoding {
    var x: Double = 0.0
    var name: String = ""

    func encode(with aCoder: NSCoder) {
        aCoder.encode(x, forKey: "x")
        aCoder.encode(name, forKey: "name")
    }

    required convenience init?(coder aDecoder: NSCoder) {
        guard let name = aDecoder.decodeObject(forKey: "name") as? String else { return nil }
        self.init(x: aDecoder.decodeDouble(forKey: "x"), name: name)
    }
}
```

### 2. **Enhancing Security with `NSSecureCoding`**

To mitigate vulnerabilities where attackers inject data into already constructed objects, NSSecureCoding offers an enhanced protocol. Classes conforming to NSSecureCoding must verify the type of objects during decoding, ensuring that only the expected object types are instantiated. However, it's crucial to note that while NSSecureCoding enhances type safety, it doesn't encrypt data or ensure its integrity, necessitating additional measures for protecting sensitive information: Documented artifact: static var supportsSecureCoding: Bool { return true } let obj = decoder.decodeObject(of: MyClass.self, forKey: "myKey")

### 3. Data Archiving with `NSKeyedArchiver`

NSKeyedArchiver and its counterpart, NSKeyedUnarchiver, enable encoding objects into a file and later retrieving them. This mechanism is useful for persisting objects: Documented artifact: NSKeyedArchiver.archiveRootObject(customPoint, toFile: "/path/to/archive") let customPoint = NSKeyedUnarchiver.unarchiveObjectWithFile("/path/to/archive") as? CustomPoint

### 4. Using `Codable` for Simplified Serialization

Swift's Codable protocol combines Decodable and Encodable, facilitating the encoding and decoding of objects like String, Int, Double, etc., without extra effort: This approach supports straightforward serialization to and from property lists and JSON, enhancing data handling in Swift applications. Documented artifact: struct CustomPointStruct: Codable { var x: Double var name: String }

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
