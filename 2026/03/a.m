// https://developer.apple.com/documentation/foundation?language=objc
// https://learnxinyminutes.com/objective-c/
//
// run with
//   clang -fobjc-runtime=gnustep-2.0 -lgnustep-base -lobjc a.m && ./a.out

#import <Foundation/Foundation.h>

int main (int argc, const char *argv[]) {
  @autoreleasepool {

  const NSArray<NSString *> *gridAsAnArrayOfRowStrings = [[[
    NSString stringWithContentsOfFile:@"input"]
    stringByTrimmingCharactersInSet:NSCharacterSet.newlineCharacterSet]
    componentsSeparatedByString:@"\n"];

  const unsigned long height = [gridAsAnArrayOfRowStrings     count];
  const unsigned long width  = [gridAsAnArrayOfRowStrings[0] length];

  unsigned long p1 = 0;
  unsigned long p2 = 0;
  for (int y = 0; y < height; ++y) {
    for (int x = 0; x < width; ++x) {
      for (int size = 1; x + size < width && y + size < height; ++size) {
        for (int shift = 0; shift < size; ++shift) {
          if (  '#' != [gridAsAnArrayOfRowStrings[x+shift     ] characterAtIndex:y           ]
             || '#' != [gridAsAnArrayOfRowStrings[x+size      ] characterAtIndex:y+shift     ]
             || '#' != [gridAsAnArrayOfRowStrings[x+size-shift] characterAtIndex:y+size      ]
             || '#' != [gridAsAnArrayOfRowStrings[x           ] characterAtIndex:y+size-shift])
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
