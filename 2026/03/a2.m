#import <Foundation/Foundation.h>

int main (int argc, const char * argv[]) {
  @autoreleasepool {

  NSString *gridAsAString = [NSString stringWithContentsOfFile:@"input"];

  unsigned long width  = [gridAsAString rangeOfString:@"\n"].location;
  unsigned long height = [gridAsAString length] / (width + 1);

  unsigned long p1 = 0;
  unsigned long p2 = 0;
  for (int y = 0; y < height; ++y) {
    for (int x = 0; x < width; ++x) {
      for (int size = 1; x + size < width && y + size < height; ++size) {
        for (int shift = 0; shift < size; ++shift) {
          if (  '#' != [gridAsAString characterAtIndex:(width+1)*(y           ) + x+shift     ]
             || '#' != [gridAsAString characterAtIndex:(width+1)*(y+shift     ) + x+size      ]
             || '#' != [gridAsAString characterAtIndex:(width+1)*(y+size      ) + x+size-shift]
             || '#' != [gridAsAString characterAtIndex:(width+1)*(y+size-shift) + x           ])
            continue;

          p1 += shift == 0;
          p2++;
        }
      }
    }
  }

  NSLog(@"part 1: %lu", p1);
  NSLog(@"part 2: %lu", p2);

  }
}
