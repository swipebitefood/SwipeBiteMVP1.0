#!/usr/bin/env python3
"""
Test script to verify allergy filter logic
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient

async def test_filter():
    # Connect to database
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client['test_database']
    
    # Get all dishes
    all_dishes = await db.dishes.find().to_list(200)
    print(f"Total dishes in database: {len(all_dishes)}")
    
    # Show sample of dishes with their allergens
    print("\nSample dishes and their allergens:")
    for i, dish in enumerate(all_dishes[:10]):
        print(f"{i+1}. {dish.get('name')}: {dish.get('allergens', [])}")
    
    # Test filtering logic - exclude dairy
    print("\n\n=== Testing exclude dairy filter ===")
    excludeDairy = True
    allergen_map = {'dairy': excludeDairy}
    
    filtered = []
    for dish in all_dishes:
        allergens = dish.get('allergens', [])
        has_excluded_allergen = any(
            allergen in allergens for allergen, excluded in allergen_map.items() if excluded
        )
        if not has_excluded_allergen:
            filtered.append(dish)
        else:
            print(f"Excluded: {dish['name']} - contains {allergens}")
    
    print(f"\nResult: {len(all_dishes)} dishes -> {len(filtered)} dishes after excluding dairy")
    
    # Test filtering logic - exclude eggs
    print("\n\n=== Testing exclude eggs filter ===")
    excludeEggs = True
    allergen_map = {'eggs': excludeEggs}
    
    filtered = []
    for dish in all_dishes:
        allergens = dish.get('allergens', [])
        has_excluded_allergen = any(
            allergen in allergens for allergen, excluded in allergen_map.items() if excluded
        )
        if not has_excluded_allergen:
            filtered.append(dish)
        else:
            print(f"Excluded: {dish['name']} - contains {allergens}")
    
    print(f"\nResult: {len(all_dishes)} dishes -> {len(filtered)} dishes after excluding eggs")
    
    # Test multiple filters
    print("\n\n=== Testing multiple allergen filters (dairy + eggs) ===")
    allergen_map = {'dairy': True, 'eggs': True}
    
    filtered = []
    for dish in all_dishes:
        allergens = dish.get('allergens', [])
        has_excluded_allergen = any(
            allergen in allergens for allergen, excluded in allergen_map.items() if excluded
        )
        if not has_excluded_allergen:
            filtered.append(dish)
        else:
            print(f"Excluded: {dish['name']} - contains {allergens}")
    
    print(f"\nResult: {len(all_dishes)} dishes -> {len(filtered)} dishes after excluding dairy + eggs")
    
    # Show dishes that passed the filter
    if filtered:
        print("\n\nDishes that passed dairy + eggs filter (first 10):")
        for i, dish in enumerate(filtered[:10]):
            print(f"{i+1}. {dish['name']}: {dish.get('allergens', [])}")

asyncio.run(test_filter())
