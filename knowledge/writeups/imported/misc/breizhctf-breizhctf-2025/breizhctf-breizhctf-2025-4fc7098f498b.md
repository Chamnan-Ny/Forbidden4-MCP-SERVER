# Blind Guy - K.L.M

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1F9D57CF58551C7`
> Repository: BreizhCTF/breizhctf-2025
> Original path: blockchain/blind-guy/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/blind-guy/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Bonne nouvelle (non), lorsque l'on lance le challenge et qu'on arrive sur la page, nous remarquons qu'aucun contrat nous est fourni... Il ne nous reste plus qu'à sortir notre meilleur atout A.K.A le reverse. Pour reverse un contrat, il nous faut son bytecode, on va donc le récupérer : On se rend sur notre decompiler préféré, le mien est "Dedaub" : Lien Ici et on lui donne gentillement notre bytecode afin d'y voir plus clair (bonne blague). On obtient un output de ce genre : Après un peu de lecture et de déduction, on rend ce code un peu plus propre et on identifie la partie qui nous intéresse : Afin de faire un write-up propre, je vais créer un contrat qui va le faire automatiquement. (Dispo

## Concept

Bonne nouvelle (non), lorsque l'on lance le challenge et qu'on arrive sur la page, nous remarquons qu'aucun contrat nous est fourni... Il ne nous reste plus qu'à sortir notre meilleur atout A.K.A le reverse. Pour reverse un contrat, il nous faut son bytecode, on va donc le récupérer : On se rend sur notre decompiler préféré, le mien est "Dedaub" : Lien Ici et on lui donne gentillement notre bytecode afin d'y voir plus clair (bonne blague). On obtient un output de ce genre : Après un peu de lecture et de déduction, on rend ce code un peu plus propre et on identifie la partie qui nous intéresse : Afin de faire un write-up propre, je vais créer un contrat qui va le faire automatiquement. (Dispo

## Objective

Reproduce the documented solution for Blind Guy - K.L.M and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Contrat
- Contrat (command 2)
- Contrat (command 3)
- Solve

## Phases

### analysis: Contrat

Bonne nouvelle (non), lorsque l'on lance le challenge et qu'on arrive sur la page, nous remarquons qu'aucun contrat nous est fourni... Il ne nous reste plus qu'à sortir notre meilleur atout A.K.A le reverse. Pour reverse un contrat, il nous faut son bytecode, on va donc le récupérer : On se rend sur notre decompiler préféré, le mien est "Dedaub" : Lien Ici et on lui donne gentillement notre bytecode afin d'y voir plus clair (bonne blague). On obtient un output de ce genre : Après un peu de lectu

```bash
# $TAR = adresse du contrat cible, $RPC = URL du RPC
cast code $TAR -r $RPC

0x608060405234801561000f575f5ffd5b5060043610610055575f3560e01c806364d98f6e14610059578063799320bb14610077578063ec7eba0514610095578063ed74d933146100c5578063fe27c0f6146100e1575b5f5ffd5b6100616100ff565b60405161006e9190610446565b60405180910390f35b61007f610113565b60405161008c9190610446565b60405180910390f35b6100af60048036038101906100aa91906104bd565b610124565b6040516100bc9190610503565b60405180910390f35b6100df60048036038101906100da9190610546565b610141565b005b6100e96103c4565b6040516100f69190610503565b60405180910390f35b5f5f5f9054906101000a900460ff16905090565b5f5f9054906101000a900460ff1681565b6001602052805f5260405f205f915054906101000a900460ff1681565b5f5f9054906101000a900460ff161561018f576040517f08c379a0000000000000000000000000000000000000000000000000000000008152600401610186906105cb565b60405180910390fd5b600a60ff1660015f3373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020015f205f9054906101000a900460ff1660ff1610610221576040517f08c379a000000000000000000000000000000000000000000000000000000000815260040161021890610633565b60405180910390fd5b5f6102753360015f3373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020015f205f9054906101000a900460ff166103c9565b90508015158215150361036a5760015f3373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020015f205f81819054906101000a900460ff16809291906102db9061067e565b91906101000a81548160ff021916908360ff16021790555050600a60ff1660015f3373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020015f205f9054906101000a900460ff1660ff16036103655760015f5f6101000a81548160ff0219169083151502179055505b6103c0565b5f60015f3373ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff1681526020019081526020015f205f6101000a81548160ff021916908360ff1602179055505b5050565b600a81565b5f5f8383306040516020016103e09392919061071f565b6040516020818303038152906040528051906020012090505f6002825f6020811061040e5761040d61075b565b5b1a60f81b60f81c61041f91906107b5565b60ff161491505092915050565b5f8115159050919050565b6104408161042c565b82525050565b5f6020820190506104595f830184610437565b92915050565b5f5ffd5b5f73ffffffffffffffffffffffffffffffffffffffff82169050919050565b5f61048c82610463565b9050919050565b61049c81610482565b81146104a6575f5ffd5b50565b5f813590506104b781610493565b92915050565b5f602082840312156104d2576104d161045f565b5b5f6104df848285016104a9565b91505092915050565b5f60ff82169050919050565b6104fd816104e8565b82525050565b5f6020820190506105165f8301846104f4565b92915050565b6105258161042c565b811461052f575f5ffd5b50565b5f813590506105408161051c565b92915050565b5f6020828403121561055b5761055a61045f565b5b5f61056884828501610532565b91505092915050565b5f82825260208201905092915050565b7f4368616c6c656e676520616c726561647920736f6c76656421000000000000005f82015250565b5f6105b56019836105715
```

**Expected:** output de ce genre : Après un peu de lecture et de déduction, on rend ce code un peu plus propre et on identifie la partie qui nous intéresse : Afin de faire un write-up propre, je vais créer un contrat qui va le faire automatiquement.

### analysis: Contrat (command 2)

Bonne nouvelle (non), lorsque l'on lance le challenge et qu'on arrive sur la page, nous remarquons qu'aucun contrat nous est fourni... Il ne nous reste plus qu'à sortir notre meilleur atout A.K.A le reverse. Pour reverse un contrat, il nous faut son bytecode, on va donc le récupérer : On se rend sur notre decompiler préféré, le mien est "Dedaub" : Lien Ici et on lui donne gentillement notre bytecode afin d'y voir plus clair (bonne blague). On obtient un output de ce genre : Après un peu de lectu

Documented artifact:
bool _solved; // STORAGE[0x0] bytes 0 to 0
mapping (address => uint8) owner; // STORAGE[0x1]

function fallback() public payable { 
    revert();
}

function isSolved() public payable { 
    return _solved;
}

function solved() public payable { 
    return _solved;
}

function 0xec7eba05(address varg0) public payable { 
    require(4 + (msg.data.length - 4) - 4 >= 32);
    return owner[varg0];
}

function 0xed74d933(bool varg0) public payable { 
    require(4 + (msg.data.length - 4) - 4 >= 32);
    require(!_solved, Error('Challenge already solved!'));
    require(owner[msg.sender] > 248) % uint8(2)) == 0)) {
        owner[msg.sender] = 0;
    } else {
        require(owner[msg.sender] - uint8.max, Panic(17)); // arithmetic overflow or underflow
        owner[msg.sender] = owner[msg.sender] + 1;
        if (!(owner[msg.sender] - uint8(10))) {
            _solved = 1;
        }

**Expected:** output de ce genre : Après un peu de lecture et de déduction, on rend ce code un peu plus propre et on identifie la partie qui nous intéresse : Afin de faire un write-up propre, je vais créer un contrat qui va le faire automatiquement.

### analysis: Contrat (command 3)

Bonne nouvelle (non), lorsque l'on lance le challenge et qu'on arrive sur la page, nous remarquons qu'aucun contrat nous est fourni... Il ne nous reste plus qu'à sortir notre meilleur atout A.K.A le reverse. Pour reverse un contrat, il nous faut son bytecode, on va donc le récupérer : On se rend sur notre decompiler préféré, le mien est "Dedaub" : Lien Ici et on lui donne gentillement notre bytecode afin d'y voir plus clair (bonne blague). On obtient un output de ce genre : Après un peu de lectu

Documented artifact:
function 0xed74d933(bool varg0) public payable { //Fonction qui nous intéresse car elle manipule la variable "solved"

    require(!_solved, Error('Challenge already solved!')); // Si déjà solve, normal

    require(owner[msg.sender] < uint8(10), Error('You have already won!')); // Pareil

    if (varg0 - (uint8(keccak256(msg.sender, owner[msg.sender], address(this))) % uint8(2)) == 0) { // Si notre argument (bool donc 0 ou 1) moins le résultat de : uint8(keccak256(MonAddresse, owner[msg.sender], AdresseContrat)) modulo 2 == 0 est de 1, soit ma valeur est différente de celle calculée, alors on remet à 0 le mapping.
        owner[msg.sender] = 0;
    } 
    //
    else { //sinon, ajoute 1 au mapping
        owner[msg.sender] = owner[msg.sender] + 1;

        if (!(owner[msg.sender] - uint8(10))) { //si le mapping est = 10, alors solved = true et WIN WIN WIN
            _solved = 1;
        }
    }
}

**Expected:** output de ce genre : Après un peu de lecture et de déduction, on rend ce code un peu plus propre et on identifie la partie qui nous intéresse : Afin de faire un write-up propre, je vais créer un contrat qui va le faire automatiquement.

### exploitation: Solve

Une fois le contrat créé, on le déploie, et on appelle la fonction solve: \$ATK = adresse du contrat attack, \$TAR = adresse du contrat cible, \$PK = clé privée, \$RPC = URL du RPC Win ! On récupère ensuite notre flag sur la plateforme.

```bash
cast send $ATK "setTarget(address)" $TAR -r $RPC --private-key $PK
cast send $ATK "solve()" -r $RPC --private-key $PK
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `blockchain/blind-guy/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/blind-guy/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
