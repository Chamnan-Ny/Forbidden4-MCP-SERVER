# 1.7.2 Dalvik 指令集

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AE06B4F5C58A66B`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/1.7.2_dalvik.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.7.2_dalvik.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF All In One
**Difficulty:** 

## Description

Android 程序运行在 Dalvik 虚拟机中，它与传统的 Java 虚拟机不同，完全基于寄存器架构，数据通过直接通过寄存器传递，大大提高了效率。Dalvik 虚拟机属于 Android 运行时环境，它与一些核心库共同承担 Android 应用程序的运行工作。Dalvik 虚拟机有自己的指令集，即 smali 代码，下面会详细介绍它们。

## Concept

Android 程序运行在 Dalvik 虚拟机中，它与传统的 Java 虚拟机不同，完全基于寄存器架构，数据通过直接通过寄存器传递，大大提高了效率。Dalvik 虚拟机属于 Android 运行时环境，它与一些核心库共同承担 Android 应用程序的运行工作。Dalvik 虚拟机有自己的指令集，即 smali 代码，下面会详细介绍它们。

## Objective

Reproduce the documented solution for 1.7.2 Dalvik 指令集 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 类型、方法和字段
- 方法调用指令
- smali 语法
- 循环语句

## Phases

### analysis: 类型、方法和字段

Dalvik 字节码只有基本类型和引用类型两种。除了对象类型和数组类型是引用类型外，其余的都是基本类型： 对象类型格式是 L/;，如 String 表示为 Ljava/lang/String;。 数组类型格式是 [ 加上类型，如 int[] 表示为 [I，int[][] 表示为 [[I。 Dalvik 使用方法名、类型参数和返回值来描述一个方法。方法格式如下： 例如把下面的 Java 代码转换成 smali： 字段格式如下：

Documented artifact:
Lpackage/name/ObjectName;->MethodName(III)Z

**Expected:** # Java
String method(int, int [][], int, String, Object[])

# smali
.method method(I[[IILjava/lang/String;[Ljava/lang/Object;)Ljava/lang/String;
.end method
...
Lpackage/name/ObjectName;->FieldName:Ljava/lang/String;

### analysis: 方法调用指令

用于调用类实例的方法，基础指令为 invoke，有 invoke-kind {vC, vD, vE, vF, vG}, meth@BBBB 和 invoke-kind/range {vCCCC .. vNNNN}, meth@BBBB 两类。扩展为 invoke-kind/jumbo {vCCCC .. vNNNN}, meth@BBBBBBBB 这类指令。 根据方法类型的不同，共有如下五条方法调用指令： invoke-virtual 或 invoke-virtual/range：调用实例的虚方法 invoke-super 或 invoke-super/range：调用实例的父类方法 invoke-direct 或 invoke-direct/range：调用实例的直接方法 invoke-static 或 invoke-static/range：调用实例的静态方法 invoke-interface 或 invoke-interface/range：调用实例的接口方法 方法调用的返回值必须使用 move-result* 指令来获取，如：

**Expected:** invoke-static {}, Landroid/os/Parcel;->obtain()Landroid/os/Parcel;
move-result-object v0

### analysis: smali 语法

类声明： 字段声明： 方法声明： 需要注意的是，在一些老教程中，会看到 .parameter，表示使用的寄存器个数，但在最新的语法中已经不存在了，取而代之的是 .param，表示方法参数。 接口声明： 注释声明：

**Expected:** .class  [修饰关键字] 
.super 
.source 
...
# static fields
.field  static [修饰关键字] :

# instance fields
.field  [修饰关键字] :
...
# direct methods
.method  [修饰关键字] 
    [.locals]
    [.param]
    [.prologue]
    [.line]

.end method

# virtual methods
.method  [修饰关键字] 
    [.locals]
    [.param]
    [.prologue]
    [.line]

.end method
...
# interfaces
.implements 
...
# annotations
.annotation [注释属性] 
    [注释字段 = 值]
.end annotation

### analysis: 循环语句

比如下面的 Java 代码： 对应下面的 smali：

```java
public void encrypt(String str) {
    String ans = "";
    for (int i = 0 ; i < str.length(); i++){
        ans += str.charAt(i);
    }
    Log.e("ans:", ans);
}
```

**Expected:** # for
Iterator  = ;
for( :){
    [处理单个对象的代码体]
}

# while
Iterator  = ;
while(.hasNext()){
      = .next();
    [处理单个对象的代码体]
}
...
# public void encrypt(String str) {
.method public encrypt(Ljava/lang/String;)V
.locals 4
.parameter p1, "str"    # Ljava/lang/String;
.prologue

# String ans = "";
const-string v0, ""
.local v0, "ans":Ljava/lang/String;

# for (int i  0 ; i v1
const/4 v1, 0x0
.local v1, "i":I
:goto_0     # for_start_place

# str.length()=>v2
invoke-virtual {p1}, Ljava/lang/String;->length()I
move-result v2

# i v2
new-instance v2, Ljava/lang/StringBuilder;
invoke-direct {v2}, Ljava/lang/StringBuilder;->()V
invoke-virtual {v2, v0}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
move-result-object v2

#str.charAt(i) => v3
invoke-virtual {p1, v1}, Ljava/lang/String;->charAt(I)C
move-result v3

# ans += v3 =>v0
invoke-virtual {v2, v3}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
move-result-object v2
invoke-virtual {v2}, Ljava/lang/St

### analysis: switch 语句

对应下面的 smali： 根据 switch 语句的不同，case 也有两种方式：

```java
public void encrypt(int flag) {
        String ans = null;
        switch (flag){
            case 0:
                ans = "ans is 0";
                break;
            default:
                ans = "noans";
                break;
        }
        Log.v("ans:", ans);
    }
```

**Expected:** # public void encrypt(int flag) {
.method public encrypt(I)V
    .locals 2
    .param p1, "flag"    # I
    .prologue

# String ans = null;
    const/4 v0, 0x0
    .local v0, "ans":Ljava/lang/String;

# switch (flag){
    packed-switch p1, :pswitch_data_0   # pswitch_data_0指定case区域的开头及结尾

# default: ans="noans"
    const-string v0, "noans"

# Log.v("ans:", ans)
    :goto_0
    const-string v1, "ans:"
    invoke-static {v1, v0}, Landroid/util/Log;->v(Ljava/lang/String;Ljava/lang/String;)I
    return-void

# case 0: ans="ans is 0"
    :pswitch_0            # pswitch_
    const-string v0, "ans is 0"
    goto :goto_0          # break
    nop
    :pswitch_data_0 #case区域的结束
    .packed-switch 0x0    # 定义case的情况
        :pswitch_0   #case 0
    .end packed-switch
.end method
...
# packed-switch
packed-switch p1, :pswitch_data_0
...
:pswitch_data_0
.packed-switch 0x0
    :pswitch_0
    :pswitch_1

# spase-switch
sparse-switch p1,:sswitch_data_0
...
sswitch_data_0
.sparse-switch
    0xa -> : sswitch_0
    0xb -> : sswitch_1 # 字符会转化成数组

### analysis: try-catch 语句

对应的下面的 smali：

```java
public void encrypt(int flag) {
    String ans = null;
    try {
        ans = "ok!";
    } catch (Exception e){
        ans = e.toString();
    }
    Log.d("error", ans);
}
```

**Expected:** # public void encrypt(int flag) {
.method public encrypt(I)V
    .locals 3
    .param p1, "flag"    # I
    .prologue

# String ans = null;
    const/4 v0, 0x0
    .line 20
    .local v0, "ans":Ljava/lang/String;

# try { ans="ok!"; }
    :try_start_0    # 第一个try开始，
    const-string v0, "ok!"
    :try_end_0      # 第一个try结束(主要是可能有多个try)
    .catch Ljava/lang/Exception; {:try_start_0 .. :try_end_0} :catch_0

# Log.d("error", ans);
    :goto_0
    const-string v2, "error"
    invoke-static {v2, v0}, Landroid/util/Log;->d(Ljava/lang/String;Ljava/lang/String;)I
    return-void

# catch (Exception e){ans = e.toString();}
    :catch_0        #第一个catch
    move-exception v1
    .local v1, "e":Ljava/lang/Exception;
    invoke-virtual {v1}, Ljava/lang/Exception;->toString()Ljava/lang/String;
    move-result-object v0
    goto :goto_0
.end method

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/1.7.2_dalvik.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/1.7.2_dalvik.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
