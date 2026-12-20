# Smali

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD3E6893C5BE35AB`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/android/basic_operating_mechanism/java_layer/smali/smali.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/android/basic_operating_mechanism/java_layer/smali/smali.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

Android Java/Kotlin 代码最终会被编译为 dex 字节码，由 Dalvik 或 ART 运行时加载执行。ART 会根据实际情况采用解释执行、JIT 编译或 AOT 编译等方式运行这些字节码。Android 4.x 及以前主要是 Dalvik VM，Android 5.0 以后主要是 ART（Android Runtime），两者都执行 .dex 中的 Dalvik 字节码格式，但执行方式不同： Dalvik 时代：主要依赖解释执行（Interpreter）配合 JIT（Just-In-Time）编译 ART 时代：早期大量采用 AOT（Ahead-Of-Time）编译，现在又结合 AOT、JIT、Interpreter 混合执行 由于 DEX 字节码可读性较差，逆向工程领域开发了一些其他的形式进行表示，目前通常使用 smali 语法作为其汇编表示形式。借助 apktool、baksmali 等工具，研究人员可以将 dex 文件反汇编为多个 smali 文件进行分析。一般情况下，一个 smali 文件对应一个 Java 类（包括内部类、匿名类等生成的独立类文件）。 Dalvik/ART 采用基于寄存器的虚拟机架构，因此 smali 指令主要围绕虚拟寄存器展开。需要注意的是，这些寄存器并非真实 CPU 寄存器，运行时可能被映射到 CPU 寄存器、栈帧或其他内存位置，具体实现由运行时系统决定。

## Concept

Android Java/Kotlin 代码最终会被编译为 dex 字节码，由 Dalvik 或 ART 运行时加载执行。ART 会根据实际情况采用解释执行、JIT 编译或 AOT 编译等方式运行这些字节码。Android 4.x 及以前主要是 Dalvik VM，Android 5.0 以后主要是 ART（Android Runtime），两者都执行 .dex 中的 Dalvik 字节码格式，但执行方式不同： Dalvik 时代：主要依赖解释执行（Interpreter）配合 JIT（Just-In-Time）编译 ART 时代：早期大量采用 AOT（Ahead-Of-Time）编译，现在又结合 AOT、JIT、Interpreter 混合执行 由于 DEX 字节码可读性较差，逆向工程领域开发了一些其他的形式进行表示，目前通常使用 smali 语法作为其汇编表示形式。借助 apktool、baksmali 等工具，研究人员可以将 dex 文件反汇编为多个 smali 文件进行分析。一般情况下，一个 smali 文件对应一个 Java 类（包括内部类、匿名类等生成的独立类文件）。 Dalvik/ART 采用基于寄存器的虚拟机架构，因此 smali 指令主要围绕虚拟寄存器展开。需要注意的是，这些寄存器并非真实 CPU 寄存器，运行时可能被映射到 CPU 寄存器、栈帧或其他内存位置，具体实现由运行时系统决定。

## Objective

Reproduce the documented solution for Smali and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 普通字段
- 普通字段 (command 2)
- 静态字段
- 静态字段 (command 2)

## Phases

### analysis: 普通字段

声明如下 其中访问权限修饰符可以为： public private protected 非权限修饰符可以为： final volatile transient 举个例子，如下 这里声明其实如下

Documented artifact:
# instance fields
.field private str1:Ljava/lang/String;

**Expected:** #instance fields
.field  [非权限修饰符] :

### analysis: 普通字段 (command 2)

声明如下 其中访问权限修饰符可以为： public private protected 非权限修饰符可以为： final volatile transient 举个例子，如下 这里声明其实如下

```java
private java.lang.String str1;
```

**Expected:** #instance fields
.field  [非权限修饰符] :

### analysis: 静态字段

一般表示如下 这里我们就不介绍相应内容了，直接给出一个例子 其实声明如下

Documented artifact:
#static fields
.field  static [修饰词] :

**Expected:** # static fields
.field public static str2:Ljava/lang/String;

### analysis: 静态字段 (command 2)

一般表示如下 这里我们就不介绍相应内容了，直接给出一个例子 其实声明如下

```java
public static java.lang.String str2;
```

**Expected:** # static fields
.field public static str2:Ljava/lang/String;

### analysis: 方法

在 smali 代码中，方法一般的展现形式如下 其中第一行以注释形式描述方法的类型，一般是反编译工具添加上去的，分为两种类型 直接方法，direct method 虚方法，virtual method 访问权限可能有有以下形式，与 java 中的一一对应 public private protected 修饰符主要有以取值范围 static，表明该方法是静态方法 方法原型一般为 方法名(参数类型描述符)返回值类型描述符 。与java方法中不一样的是，在 smali 的这个方法原型中不会有参数对应的名字的，对应参数的名字可能会在.parameter中进行指定。 .locals 会指定方法使用的局部变量。 .parameter 的个数与方法的使用的参数格式一致，每一条语句声明一个参数。如果方法是非静态方法的话，我们会使用 p0 来表示this，即当前对象，否则的话，参数就正常用 p0 开始。 .prologue 指定程序的开始处。混淆过后的代码可能会没有这一说明。 .line 指定相应的代码在原 java 文件的行数。如果程序进行了混淆，一般就不会有这一行了。 举个例子，，，，找个合适的例

**Expected:** # 描述方法类型
.method  [修饰符] 
      
      [.parameter]
      [.prologue]
      [.line]
      
      [.line]
      
.end

### analysis: 基本类信息

如下 其中，<> 中的内容必须存在，[] 的内容是可选的。访问权限修饰符即所谓的 public，protected，private。而非权限修饰符则指的是final，abstract。举个例子 可以看出我们类的访问权限是public，非权限修饰符为final，类名为com.a.b.c，它继承了父类java.lang.object，对应的源文件为Demo.java。

Documented artifact:
.class public final Lcom/a/b/c;
.super Ljava/lang/Object;
.source "Demo.java"

**Expected:** .class  [非权限修饰符] 
.super 
.source

### analysis: 接口

如果一个类实现了某个接口，则会通过.implements进行，如下: 给个例子，一般来说，smali都会对其进行注释表明它是一个接口。

Documented artifact:
#interfaces
.implements

### analysis: 接口 (command 2)

如果一个类实现了某个接口，则会通过.implements进行，如下: 给个例子，一般来说，smali都会对其进行注释表明它是一个接口。

Documented artifact:
# interfaces
.implements Landroid/view/View$OnClickListener;

### analysis: 类的引用

在smali代码中，我们会使用 this 来表示父类的引用，对于父类的中的子类，我们会根据其层数来进行引用，其格式为this$[层数] ，举个例子 比如说thirdinner 引用firstinner 其会使用this$1 来进行引用。而且，对于this$x 这样的字段都会被定义为synthetic 类型，表明这种字段是由编译器自动生成的，在源代码里并没有这样的字段。 此外，在smali中，每个类都会对应一个 smali 文件，这几个类对应的 smali 文件名分别为

```java
public class MainActivity extends Activity {   //this$0
   public class firstinner  //this$1
   {
      public class secondinner //this$2
      {
         public class thirdinner //this$3
         {

         }
      }
   }
}
```

### analysis: 类的引用 (command 2)

在smali代码中，我们会使用 this 来表示父类的引用，对于父类的中的子类，我们会根据其层数来进行引用，其格式为this$[层数] ，举个例子 比如说thirdinner 引用firstinner 其会使用this$1 来进行引用。而且，对于this$x 这样的字段都会被定义为synthetic 类型，表明这种字段是由编译器自动生成的，在源代码里并没有这样的字段。 此外，在smali中，每个类都会对应一个 smali 文件，这几个类对应的 smali 文件名分别为

Documented artifact:
MainActivity.smali
MainActivity$firstinner.smali
MainActivity$firstinner$secondinner.smali
MainActivity$firstinner$thirdinner.smali

### analysis: 注解

注解的格式如下 其中，如果注解范围是类的话，注解会直接出现在 smali 文件中。如果注解范围是方法或者字段的话，会包含在相应的方法或者字段的定义中。

**Expected:** #annotations
.annotation [注解的属性] 
    [注解字段=值]
    ...
.end

### analysis: 数据定义指令

举个例子，如果java代码如下 那么编译之后得到的代码如下 可以看出，根据数据类型大小的不同，会采用不同的语法。此外，我们可以看到float的字面值是0x3dcccccd，这其实就是0.1。关于浮点数在计算机中的存在形式，请自行网上搜索。此外，一般来说，smali会自动帮我们将string的id转换为其真正的字符串。

```java
boolean z = true;
z = false;
byte b = 1;
short s = 2;
int i = 3;
long l = 4;
float f = 0.1f;
double d = 0.2;
String str = "test";
Class c = Object.class;
```

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/android/basic_operating_mechanism/java_layer/smali/smali.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/android/basic_operating_mechanism/java_layer/smali/smali.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
