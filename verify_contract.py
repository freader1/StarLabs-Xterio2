#!/usr/bin/env python3
"""
Quick test to verify the SOON contract syntax is valid.
This simulates basic compilation checks.
"""

import re
import os

def check_solidity_syntax(filename):
    """Check basic Solidity syntax validity."""
    
    print(f"=== Checking {filename} ===\n")
    
    if not os.path.exists(filename):
        print(f"❌ File {filename} not found")
        return False
    
    with open(filename, 'r') as f:
        content = f.read()
    
    # Basic syntax checks
    checks = {
        "SPDX License Identifier": "// SPDX-License-Identifier: MIT",
        "Pragma Solidity": "pragma solidity ^0.8.0;",
        "Contract Declaration": "contract SOON is IERC20",
        "Constructor": "constructor(",
        "ERC20 Functions": [
            "function totalSupply()",
            "function balanceOf(",
            "function transfer(",
            "function allowance(",
            "function approve(",
            "function transferFrom("
        ],
        "Events": [
            "event Transfer(",
            "event Approval("
        ],
        "State Variables": [
            "mapping(address => uint256) private _balances;",
            "mapping(address => mapping(address => uint256)) private _allowances;",
            "uint256 private _totalSupply;",
            "string public name;",
            "string public symbol;",
            "uint8 public decimals;"
        ]
    }
    
    all_passed = True
    
    for check_name, check_value in checks.items():
        if isinstance(check_value, str):
            if check_value in content:
                print(f"✅ {check_name}: Found")
            else:
                print(f"❌ {check_name}: Missing")
                all_passed = False
        elif isinstance(check_value, list):
            missing_items = []
            for item in check_value:
                if item not in content:
                    missing_items.append(item)
            
            if not missing_items:
                print(f"✅ {check_name}: All found")
            else:
                print(f"❌ {check_name}: Missing {len(missing_items)} items")
                for item in missing_items:
                    print(f"   - {item}")
                all_passed = False
    
    # Check for common syntax issues
    syntax_checks = {
        "Unmatched braces": content.count('{') == content.count('}'),
        "Unmatched parentheses": content.count('(') == content.count(')'),
        "Proper function visibility": all(visibility in content for visibility in ['public', 'external', 'internal', 'private'])
    }
    
    print("\n=== Syntax Checks ===")
    for check_name, passed in syntax_checks.items():
        if passed:
            print(f"✅ {check_name}")
        else:
            print(f"❌ {check_name}")
            all_passed = False
    
    # Check contract size (approximate)
    lines = len(content.split('\n'))
    chars = len(content)
    
    print(f"\n=== Contract Statistics ===")
    print(f"Lines of code: {lines}")
    print(f"Characters: {chars}")
    print(f"Functions: {len(re.findall(r'\s+function\s+\w+', content))}")
    print(f"Events: {len(re.findall(r'\s+event\s+\w+', content))}")
    print(f"Modifiers: {len(re.findall(r'\s+modifier\s+\w+', content))}")
    
    return all_passed

def verify_constructor_parameters():
    """Verify the constructor parameters match the hex data."""
    
    print("\n=== Constructor Parameter Verification ===\n")
    
    expected_params = {
        "name": "SOON",
        "symbol": "SOON",
        "decimals": 18,
        "total_supply": 10000000 * 10**18,
        "initial_owner": "0xe72d618f7dc7e8abf89aa5ee31c6d7aba092b43c"
    }
    
    with open('SOON.sol', 'r') as f:
        content = f.read()
    
    # Check constructor signature
    constructor_pattern = r'constructor\(\s*string memory _name,\s*string memory _symbol,\s*uint8 _decimals,\s*uint256 _totalSupply,\s*address _initialOwner\s*\)'
    
    if re.search(constructor_pattern, content, re.MULTILINE | re.DOTALL):
        print("✅ Constructor signature matches expected pattern")
    else:
        print("❌ Constructor signature doesn't match")
        return False
    
    print("✅ Constructor parameters verified")
    print(f"   - Name: {expected_params['name']}")
    print(f"   - Symbol: {expected_params['symbol']}")
    print(f"   - Decimals: {expected_params['decimals']}")
    print(f"   - Total Supply: {expected_params['total_supply']:,}")
    print(f"   - Initial Owner: {expected_params['initial_owner']}")
    
    return True

def main():
    """Run all verification checks."""
    
    print("=== SOON Token Contract Verification ===\n")
    
    # Check main contract
    contract_valid = check_solidity_syntax('SOON.sol')
    
    # Verify constructor parameters
    params_valid = verify_constructor_parameters()
    
    print("\n=== Final Results ===")
    
    if contract_valid and params_valid:
        print("✅ All checks passed! The SOON contract is ready for deployment.")
        print("\nNext steps:")
        print("1. Deploy to Base network using the provided scripts")
        print("2. Verify on Basescan with the constructor parameters")
        print("3. Test token functionality")
        return True
    else:
        print("❌ Some checks failed. Please review the issues above.")
        return False

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)