# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C39DDCAF9A681B0`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: web/Provisioned/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/web/Provisioned/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Provisioned 24th July 2026 Prepared By: lordrukie Challenge Author(s): lordrukie Difficulty: Easy Classification: Official

## Concept

GatehouseRepository::importMonthlyLedger() handles the ledger value: The vulnerable line is: The ledger parameter is attacker-controlled and is passed directly into PHP's unserialize(). The result must be an array: A payload containing only an object is rejected, so the top-level serialized value must be an array. The array is then passed into importMonthlyRecords() and eventually into normalizeMonthlyGoods(): The most important line is: If month contains an object, PHP casts it to a string. If the class implements toString(), that method is called. The payload shape is: The relevant path is:

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding of HTTP requests and responses
- Basic PHP source code review
- Familiarity with PHP serialization and magic methods
- Awareness of Composer vendor dependencies

## Tools

curl, file, docker

## Phases

### enumeration: Initial Enumeration

Starting with opening the application, we can see the public Eastreach Provision Office page. The page looks like a supply-status board for city wards. It shows a "Ward supply updates" header, a rotating notice section, a ward map, and a monthly goods section. There is not much we can do on the index page. The ward markers only change the visible ward details, and the month selector only changes which public goods table is displayed. Since the public interface does not expose an obvious input th

Documented artifact:
WORKDIR /var/www/html

RUN curl -fsSL "https://downloads.joomla.org/cms/joomla6/6-1-2/Joomla_6-1-2-Stable-Full_Package.zip?format=zip" \
        -o /tmp/joomla.zip && \
    rm -rf /var/www/html/* && \
    unzip -q /tmp/joomla.zip -d /var/www/html && \
    rm /tmp/joomla.zip && \
    chown -R www-data:www-data /var/www/html

COPY plugin/ /opt/extensions/plg_system_gatehouse

**Expected:** challenge/
|-- Dockerfile
|-- docker-compose.yml
|-- plugin/
|   |-- gatehouse.xml
|   |-- services/provider.php
|   `-- src/
|       |-- Extension/Gatehouse.php
|       `-- Workflow/
|           |-- GatehouseRenderer.php
|           `-- GatehouseRepository.php
`-- readflag.c

### enumeration: Initial Enumeration (command 2)

Starting with opening the application, we can see the public Eastreach Provision Office page. The page looks like a supply-status board for city wards. It shows a "Ward supply updates" header, a rotating notice section, a ward map, and a monthly goods section. There is not much we can do on the index page. The ward markers only change the visible ward details, and the month selector only changes which public goods table is displayed. Since the public interface does not expose an obvious input th

Documented artifact:
COPY readflag.c /tmp/readflag.c
COPY flag.txt /root/flag.txt
RUN gcc /tmp/readflag.c -o /readflag && \
    chown root:root /readflag && chmod 4755 /readflag && \
    chown root:root /root/flag.txt && chmod 600 /root/flag.txt && chmod 700 /root

**Expected:** challenge/
|-- Dockerfile
|-- docker-compose.yml
|-- plugin/
|   |-- gatehouse.xml
|   |-- services/provider.php
|   `-- src/
|       |-- Extension/Gatehouse.php
|       `-- Workflow/
|           |-- GatehouseRenderer.php
|           `-- GatehouseRepository.php
`-- readflag.c

### enumeration: Initial Enumeration (command 3)

Starting with opening the application, we can see the public Eastreach Provision Office page. The page looks like a supply-status board for city wards. It shows a "Ward supply updates" header, a rotating notice section, a ward map, and a monthly goods section. There is not much we can do on the index page. The ward markers only change the visible ward details, and the month selector only changes which public goods table is displayed. Since the public interface does not expose an obvious input th

```c
#include 

int main(void)
{
    system("/bin/cat /root/flag.txt");
    return 0;
}
```

**Expected:** challenge/
|-- Dockerfile
|-- docker-compose.yml
|-- plugin/
|   |-- gatehouse.xml
|   |-- services/provider.php
|   `-- src/
|       |-- Extension/Gatehouse.php
|       `-- Workflow/
|           |-- GatehouseRenderer.php
|           `-- GatehouseRepository.php
`-- readflag.c

### analysis: Understanding The Plugin

Looking at plugin/gatehouse.xml, it seems like the application registers a Joomla system plugin named gatehouse: The important part is group="system". System plugins run during Joomla's request lifecycle, so they can process requests before a normal component controller handles authorization or routing. Next, plugin/services/provider.php tells Joomla how to instantiate the plugin: The main file to analyze is plugin/src/Extension/Gatehouse.php. The plugin subscribes to two events: The onAfterInit

Documented artifact:

    plg_system_gatehouse
    Joomla\Plugin\System\Gatehouse
    
        services
        src
        media

**Expected:** /administrator/index.php?option=com_provision&view=dispatch&task=ledger.import

### analysis: Understanding The Plugin (command 2)

Looking at plugin/gatehouse.xml, it seems like the application registers a Joomla system plugin named gatehouse: The important part is group="system". System plugins run during Joomla's request lifecycle, so they can process requests before a normal component controller handles authorization or routing. Next, plugin/services/provider.php tells Joomla how to instantiate the plugin: The main file to analyze is plugin/src/Extension/Gatehouse.php. The plugin subscribes to two events: The onAfterInit

```php
return new class () implements ServiceProviderInterface {
    public function register(Container $container): void
    {
        $container->set(
            PluginInterface::class,
            $container->lazy(Gatehouse::class, function (Container $container) {
                $plugin = new Gatehouse(
                    (array) PluginHelper::getPlugin('system', 'gatehouse')
                );

                $plugin->setApplication(Factory::getApplication());
                $plugin->setDispatcher($container->get(DispatcherInterface::class));

                return $plugin;
            })
        );
    }
};
```

**Expected:** /administrator/index.php?option=com_provision&view=dispatch&task=ledger.import

### analysis: Understanding The Plugin (command 3)

Looking at plugin/gatehouse.xml, it seems like the application registers a Joomla system plugin named gatehouse: The important part is group="system". System plugins run during Joomla's request lifecycle, so they can process requests before a normal component controller handles authorization or routing. Next, plugin/services/provider.php tells Joomla how to instantiate the plugin: The main file to analyze is plugin/src/Extension/Gatehouse.php. The plugin subscribes to two events: The onAfterInit

```php
final class Gatehouse extends CMSPlugin implements SubscriberInterface
{
    public static function getSubscribedEvents(): array
    {
        return [
            'onAfterInitialise' => 'onAfterInitialise',
            'onAfterRoute' => 'onAfterRoute',
        ];
    }
}
```

**Expected:** /administrator/index.php?option=com_provision&view=dispatch&task=ledger.import

### analysis: Finding The Vulnerability

GatehouseRepository::importMonthlyLedger() handles the ledger value: The vulnerable line is: The ledger parameter is attacker-controlled and is passed directly into PHP's unserialize(). The result must be an array: A payload containing only an object is rejected, so the top-level serialized value must be an array. The array is then passed into importMonthlyRecords() and eventually into normalizeMonthlyGoods(): The most important line is: If month contains an object, PHP casts it to a string. If

```php
public function importMonthlyLedger(string $ledger): array
{
    if (trim($ledger) === '') {
        return $this->result('rejected', 'FAILED', 'Update could not be processed.');
    }

    $data = @unserialize($ledger);

    if (!is_array($data)) {
        return $this->result('rejected', 'FAILED', 'Update could not be processed.');
    }

    return $this->importMonthlyRecords($data);
}
```

**Expected:** array
`-- record
    |-- month    -> object with a useful __toString()
    `-- packages -> normal integer so the record passes validation
...
controlled ledger
-> unserialize()
-> array record is accepted
-> month is cast to string
-> __toString() is triggered

### analysis: Finding The Vulnerability (command 2)

GatehouseRepository::importMonthlyLedger() handles the ledger value: The vulnerable line is: The ledger parameter is attacker-controlled and is passed directly into PHP's unserialize(). The result must be an array: A payload containing only an object is rejected, so the top-level serialized value must be an array. The array is then passed into importMonthlyRecords() and eventually into normalizeMonthlyGoods(): The most important line is: If month contains an object, PHP casts it to a string. If

```php
$data = @unserialize($ledger);
```

**Expected:** array
`-- record
    |-- month    -> object with a useful __toString()
    `-- packages -> normal integer so the record passes validation
...
controlled ledger
-> unserialize()
-> array record is accepted
-> month is cast to string
-> __toString() is triggered

### analysis: Finding The Vulnerability (command 3)

GatehouseRepository::importMonthlyLedger() handles the ledger value: The vulnerable line is: The ledger parameter is attacker-controlled and is passed directly into PHP's unserialize(). The result must be an array: A payload containing only an object is rejected, so the top-level serialized value must be an array. The array is then passed into importMonthlyRecords() and eventually into normalizeMonthlyGoods(): The most important line is: If month contains an object, PHP casts it to a string. If

```php
if (!is_array($data)) {
    return $this->result('rejected', 'FAILED', 'Update could not be processed.');
}
```

**Expected:** array
`-- record
    |-- month    -> object with a useful __toString()
    `-- packages -> normal integer so the record passes validation
...
controlled ledger
-> unserialize()
-> array record is accepted
-> month is cast to string
-> __toString() is triggered

### analysis: Finding The Trigger Gadget

Next, search the Joomla vendor directory for toString() methods: One interesting match is Laminas\Diactoros\CallbackStream: This class stores a callback in a protected property. String conversion calls getContents(), which calls the stored callback: Through deserialization, the protected $callback property can be set in the serialized object. The callback needs a callable target with no required arguments.

```bash
rg -n "function __toString" libraries/vendor
```

**Expected:** (string) CallbackStream
-> CallbackStream->__toString()
-> CallbackStream->getContents()
-> $callback()

### analysis: Finding The Trigger Gadget (command 2)

Next, search the Joomla vendor directory for toString() methods: One interesting match is Laminas\Diactoros\CallbackStream: This class stores a callback in a protected property. String conversion calls getContents(), which calls the stored callback: Through deserialization, the protected $callback property can be set in the serialized object. The callback needs a callable target with no required arguments.

```php
class CallbackStream implements StreamInterface, Stringable
{
    /** @var callable|null */
    protected $callback;

    public function __construct(callable $callback)
    {
        $this->attach($callback);
    }

    public function __toString(): string
    {
        return $this->getContents();
    }

    public function detach(): ?callable
    {
        $callback       = $this->callback;
        $this->callback = null;
        return $callback;
    }

    public function getContents(): string
    {
        $callback = $this->detach();
        return $callback !== null ? (string) $callback() : '';
    }
}
```

**Expected:** (string) CallbackStream
-> CallbackStream->__toString()
-> CallbackStream->getContents()
-> $callback()

### analysis: Finding The PHPMailer Gadget

CallbackStream calls the callback without arguments: The target method should: take no required arguments be reachable from a loaded vendor class use object properties controlled through serialization reach command execution or another callback sink Looking through Joomla's vendor dependencies, PHPMailer is available. The class PHPMailer\PHPMailer\PHPMailer has a public send() method with no required arguments: send() requires enough object state for preSend() to pass. At minimum, PHPMailer need

```php
$callback()
```

**Expected:** Gatehouse::onAfterRoute()
-> GatehouseRepository::importMonthlyLedger()
-> unserialize($ledger)
-> GatehouseRepository::normalizeMonthlyGoods()
-> (string) $entry['month']
-> Laminas\Diactoros\CallbackStream->__toString()
-> Laminas\Diactoros\CallbackStream->getContents()
-> PHPMailer\PHPMailer\PHPMailer->send()
-> PHPMailer->postSend()
-> PHPMailer->sendmailSend()
-> PHPMailer->edebug('Sendmail path: ' . $this->Sendmail)
-> call_user_func('system', $debugMessage, 4)
-> /readflag

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `web/Provisioned/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/web/Provisioned/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
