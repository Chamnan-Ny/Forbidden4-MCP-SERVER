# ios serialisation and encoding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-280424A22E39E474`
> Repository: shishirsub10/hacktricks
> Original path: mobile-pentesting/ios-pentesting/ios-serialisation-and-encoding.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/ios-serialisation-and-encoding.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Code and more information in https://mas.owasp.org/MASTG/iOS/0x06h-Testing-Platform-Interaction/#object-persistence.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @carlospolopm. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. Code and more information in https://mas.owasp.org/MASTG/iOS/0x06h-Testing-Platform-Interaction/#object-persistence.

## Objective

Reproduce the documented solution for ios serialisation and encoding and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- NSCoding`** Implementation
- Enhancing Security with `NSSecureCoding
- Data Archiving with `NSKeyedArchiver
- Using `Codable` for Simplified Serialization

## Tools

file

## Phases

### analysis: **`NSCoding`** Implementation

To implement NSCoding, a class must inherit from NSObject or be marked as @objc. This protocol mandates the implementation of two methods for encoding and decoding instance variables:

```swift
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

### analysis: **Enhancing Security with `NSSecureCoding`**

To mitigate vulnerabilities where attackers inject data into already constructed objects, NSSecureCoding offers an enhanced protocol. Classes conforming to NSSecureCoding must verify the type of objects during decoding, ensuring that only the expected object types are instantiated. However, it's crucial to note that while NSSecureCoding enhances type safety, it doesn't encrypt data or ensure its integrity, necessitating additional measures for protecting sensitive information:

Documented artifact:
static var supportsSecureCoding: Bool {
    return true
}

let obj = decoder.decodeObject(of: MyClass.self, forKey: "myKey")

### analysis: Data Archiving with `NSKeyedArchiver`

NSKeyedArchiver and its counterpart, NSKeyedUnarchiver, enable encoding objects into a file and later retrieving them. This mechanism is useful for persisting objects:

Documented artifact:
NSKeyedArchiver.archiveRootObject(customPoint, toFile: "/path/to/archive")
let customPoint = NSKeyedUnarchiver.unarchiveObjectWithFile("/path/to/archive") as? CustomPoint

### analysis: Using `Codable` for Simplified Serialization

Swift's Codable protocol combines Decodable and Encodable, facilitating the encoding and decoding of objects like String, Int, Double, etc., without extra effort: This approach supports straightforward serialization to and from property lists and JSON, enhancing data handling in Swift applications.

Documented artifact:
struct CustomPointStruct: Codable {
    var x: Double
    var name: String
}

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `mobile-pentesting/ios-pentesting/ios-serialisation-and-encoding.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/mobile-pentesting/ios-pentesting/ios-serialisation-and-encoding.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
